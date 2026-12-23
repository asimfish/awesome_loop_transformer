"""A small looped transformer and a standard one, trained the same way on two tasks.

chain  Position i holds a pointer to another position. Follow one more pointer on every pass.
       Training uses 1 to 4 passes. Testing goes up to 8.
facts  Memorize a fixed random table of 25,600 facts.

    python examples/tiny_loop.py chain    # a few minutes on a laptop CPU; needs only PyTorch
    python examples/tiny_loop.py facts

Every model runs a block of 2 layers up to 4 times. A looped model stores one block and reuses it.
A standard model stores a separate block for every pass. The results in guide.md use --seeds 3.
"""
import argparse
import random
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

WIDTH, HEADS, PASSES = 48, 4, 4
POSITIONS = 16                  # chain
KEYS, VALUES = 160, 64          # facts: KEYS x KEYS questions, each with one of VALUES answers


class Layer(nn.Module):
    """An ordinary pre-norm transformer layer."""

    def __init__(self):
        super().__init__()
        self.norm1, self.norm2 = nn.LayerNorm(WIDTH), nn.LayerNorm(WIDTH)
        self.qkv, self.out = nn.Linear(WIDTH, 3 * WIDTH), nn.Linear(WIDTH, WIDTH)
        self.mlp = nn.Sequential(nn.Linear(WIDTH, 4 * WIDTH), nn.GELU(), nn.Linear(4 * WIDTH, WIDTH))

    def forward(self, h):
        batch, length, _ = h.shape
        q, k, v = self.qkv(self.norm1(h)).view(batch, length, 3, HEADS, -1).permute(2, 0, 3, 1, 4)
        attended = F.scaled_dot_product_attention(q, k, v).transpose(1, 2).reshape(batch, length, WIDTH)
        h = h + self.out(attended)
        return h + self.mlp(self.norm2(h))


class Transformer(nn.Module):
    def __init__(self, looped, vocabulary, length, answers):
        super().__init__()
        self.embed = nn.Embedding(vocabulary, WIDTH)
        self.position = nn.Linear(WIDTH, WIDTH)
        self.register_buffer("places", torch.arange(length))
        self.blocks = nn.ModuleList(nn.Sequential(Layer(), Layer()) for _ in range(1 if looped else PASSES))
        self.norm, self.head = nn.LayerNorm(WIDTH), nn.Linear(WIDTH, answers)

    def forward(self, tokens, passes):
        # A pointer to place 3 and place 3 itself share an embedding,
        # which makes lookups easy to learn.
        inputs = self.embed(tokens) + self.position(self.embed(self.places))
        h = torch.zeros_like(inputs)
        for i in range(passes):
            # With one stored block, this picks the same weights every time.
            block = self.blocks[i % len(self.blocks)]
            # Show the input again on every pass.
            h = block(h + inputs)
        return self.head(self.norm(h))


class Chain:
    shape = dict(vocabulary=POSITIONS, length=POSITIONS, answers=POSITIONS)
    tests = range(1, 2 * PASSES + 1)

    def batch(self, generator, passes, size=64):
        """The pointers form one cycle, so no position returns to itself within the tested range."""
        order = torch.rand(size, POSITIONS, generator=generator).argsort(1)
        pointers = torch.empty_like(order).scatter_(1, order, order.roll(-1, 1))
        return pointers, order.gather(1, (order.argsort(1) + passes) % POSITIONS)

    def test(self, passes):
        return self.batch(torch.Generator().manual_seed(10_000 + passes), passes, size=1024)


class Facts:
    shape = dict(vocabulary=2 * KEYS, length=2, answers=VALUES)
    tests = [PASSES]

    def __init__(self):
        self.table = torch.randint(VALUES, (KEYS * KEYS,), generator=torch.Generator().manual_seed(1))

    def question(self, index):
        return torch.stack([index // KEYS, KEYS + index % KEYS], 1), self.table[index, None]

    def batch(self, generator, passes, size=512):
        return self.question(torch.randint(KEYS * KEYS, (size,), generator=generator))

    def test(self, passes):
        return self.question(torch.arange(KEYS * KEYS))


def train(task, looped, seed, steps):
    torch.manual_seed(seed)
    random.seed(seed)
    generator = torch.Generator().manual_seed(seed)
    model = Transformer(looped, **task.shape)
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-3, weight_decay=0.01)
    schedule = torch.optim.lr_scheduler.OneCycleLR(optimizer, 2e-3, total_steps=steps, pct_start=0.1)
    for _ in range(steps):
        passes = random.randint(1, PASSES) if isinstance(task, Chain) else PASSES
        tokens, answer = task.batch(generator, passes)
        logits = model(tokens, passes)[:, :answer.shape[1]]
        loss = F.cross_entropy(logits.flatten(0, 1), answer.flatten())
        optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        schedule.step()
    return model


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("task", choices=["chain", "facts"])
    parser.add_argument("--seeds", type=int, default=1)
    parser.add_argument("--steps", type=int, default=2000)
    args = parser.parse_args()
    task = Chain() if args.task == "chain" else Facts()
    for looped in (True, False):
        for seed in range(args.seeds):
            begin = time.time()
            model = train(task, looped, seed, args.steps)
            size = sum(p.numel() for p in model.parameters())
            print(f"{'looped' if looped else 'standard'}, seed {seed}: {size:,} parameters, {time.time() - begin:.0f} s")
            for passes in task.tests:
                if passes > PASSES and not looped:
                    break                               # A standard model has no layers left to run.
                tokens, answer = task.test(passes)
                with torch.no_grad():
                    right = model(tokens, passes)[:, :answer.shape[1]].argmax(2) == answer
                print(f"  {passes} pass{'es' * (passes > 1)}: {right.float().mean():.1%} correct", flush=True)


if __name__ == "__main__":
    main()

# Looped transformers: an introduction

[Back to the overview](README.md)

A looped transformer runs the same layers more than once. This page explains how that works, shows it in code, measures what it does on two small tasks, and helps you decide whether it fits your problem. It takes about ten minutes to read.

## The idea

A standard transformer passes its input through a stack of layers, and each layer runs once. To compute more, it needs more layers, and so more parameters.

A looped transformer reuses its layers instead. The output of the stack goes back in as input, and the same weights run again.

![Animation: the input passes through the same three layers several times. The hidden state loops back each time, and the next-word prediction becomes more certain.](assets/overview.svg)

Two layers run four times do as much work as eight layers, but store a quarter of the weights. The number of loops can also change after training, so one model can spend more effort on harder inputs.

The computation is not free. Eight layer runs cost the same whether or not the weights repeat. Looping saves **parameters**, not **compute**, and most confusion about it comes from mixing up the two.

## In code

This is the core of the model in [examples/tiny_loop.py](examples/tiny_loop.py):

```python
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
```

A looped model and a standard one differ in a single place. The looped model stores one block and uses it on every pass. The standard model stores a separate block for each pass. Everything else is the same.

Larger models usually need two more things:

- **The input again on every pass,** so that the hidden state does not drift away from the question. In this tiny model, one test without it scored about the same.
- **Smaller updates.** A shared layer pushes the state in a similar direction every time, so updates pile up as loops are added. Dividing each update by the number of loops is a common remedy ([why](https://arxiv.org/abs/2606.18524)). With only four passes, the example does not need it.

## What looping does, measured

We trained both models on two small tasks. Each runs a block of two layers up to four times, or eight layers in all. The looped model stores one block, with 60,544 parameters on the first task. The standard model stores four, with 230,176.

**Following a chain.** Each of 16 places points to another place. On every pass, the model must follow one more pointer. Training uses one to four passes.

| Pointers followed | Looped, 2 stored layers | Standard, 8 stored layers |
| --- | --- | --- |
| 1 to 4, as in training | 100% | 100% |
| 5 | 100% | no layers left |
| 6 | 97% (91 to 100) | no layers left |
| 7 | 85% (64 to 95) | no layers left |
| 8 | 67% (38 to 82) | no layers left |

The looped model does as well with about a quarter of the parameters. It can also keep going past its training, because it learned a step that can be repeated. That only goes so far: accuracy falls the further it runs, and one of the three training runs fell much faster than the others.

**Memorizing facts.** Both models see the same random table of 25,600 facts for the same number of training steps.

| | Looped, 2 stored layers | Standard, 8 stored layers |
| --- | --- | --- |
| Facts recalled | 28% (27 to 29) | 74% (72 to 76) |

Here looping does not help. Running a layer again gives it no more room to store things.

These numbers are averages of three training runs, with the range in brackets where runs differ by a point or more. Guessing would score about 7% on the first task and 2% on the second. The first task is close to the best case for looping, since every pass does the same job. Language needs both kinds of work, which may be one reason results there are less clear-cut.

To run it yourself, install PyTorch and use a CPU:

```
python examples/tiny_loop.py chain
python examples/tiny_loop.py facts
```

Each takes a few minutes for one training run of both models.

## Choosing a design

These are sensible starting points from published results. The [survey](survey/en/survey_en.md) explains the evidence for each.

| Decision | Start with | Because |
| --- | --- | --- |
| Which layers to loop | The middle ones, if compute is the limit; the whole stack, if size is | The first and last layers do specialized work and are harder to reuse |
| How many loops | 2 for a fixed training budget | Most large models chose 2; some better designs gain from 3 to 5 |
| Loop count at inference | Fixed, unless you train for more | Quality is only reliable at depths the model was trained on |
| Update size | Divide by the number of loops | Repeated updates from shared layers add up |
| Gradients | Through every loop, if memory allows | It beats cutting them off early at equal compute |
| Type of model | Mixture of experts | This is where looping has won at equal training compute, though the [network's shape](https://arxiv.org/abs/2611.34821) may explain it |

## When to use looping

It is a good fit when:

- **the number of parameters is the limit**, as on a phone or a small device
- **the task refines one answer or repeats one step**, such as 3D reconstruction or following a chain of references
- **you want one model with adjustable effort** at inference

It is a poor fit when:

- **you need more knowledge.** Shared layers store no extra facts. Use a larger model, experts, or retrieval.
- **latency is the limit.** Every loop takes time. Speculative decoding helps, but measure it on your hardware.
- **you want a cheaper dense language model.** At equal training compute, standard models still tend to be better.

## Comparing fairly

Most wrong conclusions about looping come from one of these mistakes:

1. **Comparing only at equal size.** The looped model did more work. Also compare it with a standard model that costs the same to train, and with one that costs the same to run.
2. **Leaving out the unlooped control.** If you fine-tune a model and add loops, fine-tune it without loops too. Otherwise you cannot tell which change helped. If you train from scratch, include an unlooped model of the same shape.
3. **Counting FLOPs but not time.** Equal FLOPs can mean different training times and different latency.
4. **Reading a loop as a reasoning step.** In open language models, later loops mostly sharpen a prediction the model already had.
5. **Testing at one depth.** Accuracy and safety both change with the loop count. Test every depth you will allow.

The [comparison page](evidence.md) applies these checks to 31 published results.

## Where to go next

Read the five core papers in this order. Each has notes in this repository:

1. [Universal Transformers](reports/en/01_universal_transformers.md) introduced the idea.
2. [Huginn](reports/en/02_recurrent_depth_huginn.md) trained it at modern scale, with a loop count you choose at inference.
3. [Training-Free Looped Transformers](reports/en/03_training_free_looped.md) loop existing models without any training.
4. [LoopCoder-v2](reports/en/04_loopcoder_v2.md) runs loops in parallel to keep latency low.
5. [Loop the Loopies!](reports/en/05_loop_the_loopies.md) beats a standard model given the same training time.

For other explanations, including one with more than 30 diagrams, see these [blog posts](blogs.md). Then read the [survey](survey/en/survey_en.md) for the wider picture, try one of the [open models](models.md), or [search all the papers](https://asimfish.github.io/awesome_loop_transformer/).

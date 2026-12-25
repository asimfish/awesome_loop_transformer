---
title: "Looped Transformers and Recurrent Depth: A Survey"
subtitle: "How transformers that reuse their layers work, when they win, and what they cost"
author: "awesome_loop_transformer project"
date: "2026-12-24 (second edition; first edition 2026-09-06)"
---

# Summary

A looped transformer runs the same layers several times, so it can compute more without storing more parameters. The idea dates from 2018. In 2025 and 2026 it moved from small experiments to pretrained models with tens of billions of parameters, and one 700B-parameter model has been fine-tuned with a second pass.

What the evidence supports in December 2026:

- **At equal size, looping usually wins.** It also does more computation, so this says little about efficiency.
- **At equal training compute, results are split.** Several mixture-of-experts recipes beat standard models, although a controlled study at up to 3B parameters credits the network's shape, not the reuse of weights. Plain looping of dense language models tends to lose, by a little or a lot depending on the study and the loop count.
- **Inference is where the cost lands.** Each loop adds time and, by default, another key-value cache. Speculative decoding and cache compression recover much of it.
- **A loop is not a reasoning step.** Later loops mostly sharpen a prediction that is already there. In open looped models, longer written reasoning helps more than extra loops at equal compute.
- **Behavior changes with the loop count.** This includes safety, so a model must be tested at every depth it can run at.

This edition replaces the September text and its two updates with one current account. [Appendix B](#appendix-b-what-changed-since-the-first-edition) lists what changed. Most results come from preprints, are reported by their own authors, and have not been reproduced here.

# How to read this survey

| Time | Read |
|---|---|
| 5 minutes | The summary above and the headings of section 4 |
| 30 minutes | Sections 1 and 4, then Appendix A on common misreadings |
| 2 hours | Everything, plus the [detailed reports](../../reports/en/) on the five core papers |

New to the topic? The [introduction](../../guide.md) explains the mechanism with a small example you can run. Terms are defined in Appendix D.

# 1. What a looped transformer is

A standard transformer uses each layer once. A **looped transformer** applies the same layers repeatedly, so depth no longer depends on the number of stored parameters: a block of 4 layers run 32 times has an effective depth of 128. Other names are recurrent-depth, weight-tied, recursive, and universal transformer.

Designs differ in what repeats:

| Granularity | What repeats | Examples |
|------|-----------|--------------|
| Model loop | The whole stack; its output becomes its input | [Universal Transformer](https://arxiv.org/abs/1807.03819), [Ouro](https://arxiv.org/abs/2510.25741) |
| Block loop | A run of middle layers; the first and last layers run once | [Huginn](https://arxiv.org/abs/2502.05171), [SMELT](https://arxiv.org/abs/2609.01343) |
| Layer loop | Each layer, several times, before the next one starts | [Loopie](https://arxiv.org/abs/2607.16051) |
| Part of a layer | Only the token mixer repeats, or only the experts are shared | [MixerLoop](https://arxiv.org/abs/2608.18230), [MiMiMo](https://arxiv.org/abs/2612.13385) |

![Loop granularity](../../assets/figures/en/loop_granularity.svg)

*Figure 1. A model loop repeats the whole stack, a block loop repeats the middle, and a layer loop repeats each layer in turn. Effective depth is stored layers times loops.*

Three further choices are independent of granularity:

1. **Who sets the loop count.** It can be fixed, chosen by the user at inference, or decided for each token by a halting rule.
2. **How looping is added.** A model can be trained with loops from scratch, converted from an existing model by fine-tuning, or looped at inference with no training at all.
3. **What the loop is trained to do.** Most models simply predict the next token after the last loop. Others are trained to settle at a fixed point, to carry out a chain of thought in hidden states, or to earn reward on every loop.

# 2. How the field got here

| When | What happened |
|-----|-------------------------|
| 2016–2019 | [Neural GPUs](https://arxiv.org/abs/1511.08228) and [Adaptive Computation Time](https://arxiv.org/abs/1603.08983) introduce repeated computation and learned halting. [Universal Transformers](https://arxiv.org/abs/1807.03819) apply both to transformers. [ALBERT](https://arxiv.org/abs/1909.11942) shares layers to save memory, and [Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) solve for the loop's fixed point directly |
| 2021–2022 | Recurrent networks trained on easy problems solve harder ones by running longer ([easy to hard](https://arxiv.org/abs/2106.04537), [without overthinking](https://arxiv.org/abs/2202.05826)) |
| 2023–2024 | Theory shows what loops can compute ([programmable computers](https://arxiv.org/abs/2301.13196), [learning algorithms](https://arxiv.org/abs/2311.12424)). [MoEUT](https://arxiv.org/abs/2405.16039) is the first shared-layer model to slightly beat standard transformers on some language tasks |
| 2025 | [Huginn](https://arxiv.org/abs/2502.05171) trains a 3.5B recurrent-depth model on 800B tokens. [HRM](https://arxiv.org/abs/2506.21734) and [TRM](https://arxiv.org/abs/2510.04871) solve puzzles with millions of parameters. [Ouro](https://arxiv.org/abs/2510.25741) reaches 7.7T training tokens |
| January–August 2026 | [Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872), [LoopCoder-v2](https://arxiv.org/abs/2606.18023), and [Loopie](https://arxiv.org/abs/2607.16051), which beats a standard model given the same training time. [Nanbeige4.2-3B](https://arxiv.org/abs/2607.22083) ships as an agent model |
| September–October 2026 | [SMELT](https://arxiv.org/abs/2609.01343) fits scaling laws for looped mixture-of-experts models. The Information reports that GPT-6 Astra uses recurrent depth. [Truncate or Not?](https://arxiv.org/abs/2610.26030) finds that dense models narrowly prefer no looping at equal compute |
| November–December 2026 | [Looped mixture-of-experts models](https://arxiv.org/abs/2611.34276) of 69B and 51B beat matched baselines. [MiMiMo](https://arxiv.org/abs/2612.13385) loops a 700B model. Speculative decoding from early loops becomes a very active line of systems work ([LoopMax](https://arxiv.org/abs/2612.11533), [Floodgates](https://arxiv.org/abs/2611.33896)) |

# 3. Five papers that define the topic

| | Universal Transformers | Huginn | Training-Free Looped | LoopCoder-v2 | Loop the Loopies |
|------|---------|---------|---------|---------|---------|
| Date | 2018-07 | 2025-02 | 2026-05 | 2026-06 | 2026-07 |
| What loops | whole model | middle block | middle 4 layers | whole model, in parallel | each layer |
| Training | from scratch | from scratch, 800B tokens | none | from scratch, 18T tokens | from scratch, 3.5T tokens |
| Loop count | learned halting | about 32 in training, free at inference | 3 stages | 2 | 2 |
| Size | about 65M | 3.5B | 0.6B–30B, existing models | 7B | 20B with 2B active; 6B with 0.6B active |
| Main result | bAbI error 22.1 → 0.29 | ARC-E 49.1 → 69.9 from 4 to 32 loops | MMLU-Pro +2.64 on Qwen3-4B | SWE-bench Verified 43.0 → 64.4 with 2 loops, 27.6 with 3 | passes a reproduced Qwen3-30B-A3B after about 600B of 800B tokens |
| Often misread as | | a like-for-like win at 800B tokens; the baseline saw 180B | a large free gain | proof that three loops always hurt | equal FLOPs; it is equal training time |
| Report | [notes](../../reports/en/01_universal_transformers.md) | [notes](../../reports/en/02_recurrent_depth_huginn.md) | [notes](../../reports/en/03_training_free_looped.md) | [notes](../../reports/en/04_loopcoder_v2.md) | [notes](../../reports/en/05_loop_the_loopies.md) |

Read in order, they form one argument. Universal Transformers propose the mechanism. Huginn shows that it trains at modern scale, at a high inference cost. Training-Free Looped Transformers show that existing models already gain a little from it. LoopCoder-v2 removes most of the added latency and finds that, in its parallel design, the second loop does nearly all the work. Loopie shows that looping can win when both models get the same training time.

# 4. Ten takeaways

## 4.1 Looping can win at equal training compute, mostly in mixture-of-experts models

The standard objection to looping is that the same compute is better spent on new layers. For plain dense models it holds: [one study](https://arxiv.org/abs/2604.21106) finds that a 410M model with four loops performs like a 580M standard model but costs as much to train as a 1B one.

In 2026, several mixture-of-experts recipes got past this. [Loopie](https://arxiv.org/abs/2607.16051) passes a larger standard model when both get the same training time. [SMELT](https://arxiv.org/abs/2609.01343) matches parameters, FLOPs, and cache size, and saves 6.8% to 18.0% of training FLOPs at up to 54B non-embedding parameters. [Looped models of 69B and 51B](https://arxiv.org/abs/2611.34276) beat matched baselines by 1.16 and 2.29 points on average after 1T tokens.

The result is not universal. In a [scaling study of nearly 600 runs](https://arxiv.org/abs/2610.26030), no looping is narrowly best at equal compute. Two loops trail by 0.001 to 0.008 nats while storing 27% to 32% fewer non-embedding parameters. [Loo-P](https://arxiv.org/abs/2611.36567) narrows the gap in language without closing it, and [one looped mixture-of-experts model](https://arxiv.org/abs/2609.40316) trails a standard one on average over 14 benchmarks.

What causes the wins is in dispute. Loopie points to memory: looping stores fewer activations, which allows larger batches per device and wider layers. SMELT finds that the second pass moves attention away from uninformative tokens. [LoopTitan](https://arxiv.org/abs/2611.34821) tests the question directly. It takes a SMELT-style recipe and trains a control with the same deeper, narrower shape but no reused weights. The control keeps all of the gain, so reuse itself adds almost nothing. Part of the gain comes from a learning-rate effect that disappears with a different optimizer. The study covers one recipe, at 1.3B and 3B parameters, and measures test loss only, so larger models remain an open question.

The [comparison page](../../evidence.md) lists 31 results with what each one holds equal.

## 4.2 Two loops is a common choice, not a law

Under a fixed training budget, most large models use two loops: Loopie, SMELT, LoopCoder-v2, and [Nanbeige4.2-3B](https://arxiv.org/abs/2607.22083). Extra loops may also help less as models grow. In one study of small models, going from two to three lowers perplexity by 4.9% at 150M parameters but only 1.1% at 500M ([source](https://arxiv.org/abs/2612.04683)).

Better designs move the limit. [LOOM](https://arxiv.org/abs/2610.01153), a 700M mixture-of-experts model, does best with four or five loops at equal FLOPs. [UpLoop](https://arxiv.org/abs/2610.25004) gates each repeated layer and keeps improving Qwen3-4B at three and four loops.

The sharp drop after two loops in [LoopCoder-v2](https://arxiv.org/abs/2606.18023) has a cause of its own, according to its authors. To keep latency flat, each loop reads the previous token's state from the loop before. That mismatch costs about the same on every loop, while the gain shrinks after the second. The paper did not test the model without it. Models that loop in sequence do not pay this cost, though many still stop gaining after two loops at equal compute, SMELT among them.

When compute can vary at inference, the answer changes. On ARC-C, Huginn keeps improving up to 8 to 12 loops without examples in the prompt and up to 32 with 25 to 50 examples. One checkpoint of [Dory2.0-4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) rises from 74.8 to 94.6 on AIME25 between one and four loops, according to its model card. Most of that gain, to 91.4, comes from the second loop.

![Two regimes](../../assets/figures/en/two_regimes.svg)

*Figure 2. A fixed training budget favors few loops. A variable inference budget favors a model that can loop more on harder inputs.*

## 4.3 When compute is the limit, loop the middle layers

The first layers turn tokens into features and the last ones turn features into predictions. The middle layers are more alike, and so easier to reuse. Several results agree: SMELT loops the middle half, [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) runs the middle 12 of its 24 layers three times, and in [models looped without training](https://arxiv.org/abs/2605.23872) the best window is centered at 43% to 71% of the depth for models above 1.7B.

This is not the only design that works. Loopie loops every layer and LOOM loops the whole stack. When model size is the limit instead of compute, looping the whole stack generally works best ([source](https://arxiv.org/abs/2610.40325)).

In mixture-of-experts models, how the loop is ordered also matters. When a model is looped without training, repeating a whole block sends tokens to different experts and hurts. In models trained with loops, using different experts on each pass [can help](https://arxiv.org/abs/2605.09165). Loopie repeats one layer at a time because that scored better late in training and is simpler to run.

Sharing can also be partial. [MixerLoop](https://arxiv.org/abs/2608.18230) repeats only the token mixer and keeps 41.5% of the benefit at 110M parameters with 45.9% fewer FLOPs in the looped block. [MiMiMo](https://arxiv.org/abs/2612.13385) repeats full layers but shares only their experts, which adds 0.74% to the size of a 700B model.

## 4.4 Adding loops to a trained model can help, but count the compute

The cheapest approach needs no training. A layer can be read as one step along a path, and looping as taking smaller steps on the same path. Gains are small: up to 2.6 points, often under 1, and mostly on multiple-choice knowledge questions. Small distilled models can get worse ([source](https://arxiv.org/abs/2605.23872)).

Fine-tuning with loops gives more. [LoopRes](https://arxiv.org/abs/2611.31094) raises Qwen3-1.7B's average score by 12.7% (relative) over ordinary fine-tuning with the same training compute. [Looping the middle of 9B and 27B hybrid models](https://arxiv.org/abs/2612.35102) adds 4.8 and 4.7 points at exactly 1,024 thinking tokens. With a budget of 65K tokens, the 27B model still leads, but the 9B model falls 8.5 points behind. In all these cases the looped model spends more compute on every token.

That is the catch. [There Is No Free Loop](https://arxiv.org/abs/2610.42030) compares looped Qwen models with the same model trained without the loop, and with the best the unlooped model can do on the same inference compute, such as longer answers. Only the 0.8B model beats both. Before adopting a retrofit, run the same two comparisons, and add a larger model that costs the same to run.

## 4.5 Stable training is much better understood

Early looped models often diverged. The cause is that a shared layer pushes the hidden state in a similar direction on every pass, so updates add up linearly instead of partly canceling. Scaling each update by one over the number of loops removes much of this growth. With that rule, a learning rate tuned on the smallest model still works for up to 8 loops and 384 executed layers ([Loop-μP](https://arxiv.org/abs/2606.18524)). [DeepLoop](https://arxiv.org/abs/2607.13491) reaches a similar rule for post-norm models. Large mixture-of-experts loops may need more, such as showing the input again on every loop ([LOOM](https://arxiv.org/abs/2610.01153)).

Other findings are practical:

- **A loss on every loop does not control the scale.** Hidden states can still grow into the thousands. They need a penalty or a normalization inside the loop ([source](https://arxiv.org/abs/2606.24898)).
- **Vary the loop count during training** if it will vary at inference. This sharply reduces variation between runs on unfamiliar inputs ([source](https://arxiv.org/abs/2606.29983)).
- **Backpropagate through every loop when you can.** At equal compute, full backpropagation through fewer loops beats truncated backpropagation through more ([source](https://arxiv.org/abs/2610.26030)).

A separate line trains the loop to settle at a fixed point, using a [stability penalty](https://arxiv.org/abs/2605.26733), [convergence as the stopping rule](https://arxiv.org/abs/2606.18206), or [implicit differentiation](https://arxiv.org/abs/2605.12466). On small algorithmic tasks, loops that settle do not get worse when run for longer, while loops that drift can ([source](https://arxiv.org/abs/2608.18222)).

## 4.6 Inference is the main cost, and early loops can help pay for it

Looping multiplies work per token. At equal FLOPs, [LoopMoE](https://arxiv.org/abs/2606.04438) takes about 9% longer per token than its baseline. In [a 2026 study of adaptive looping](https://arxiv.org/abs/2609.35748), always running two loops takes 2.2 to 2.4 times as long as one pass, and choosing loops per token takes about 1.3 times.

- **Speculative decoding** gives the largest reported speedups. Early loops guess several tokens and the full depth checks them. [LoopMax](https://arxiv.org/abs/2612.11533) averages 9.9x with greedy decoding and 7.67x with sampling, and [Floodgates](https://arxiv.org/abs/2611.33896) reaches up to 7.5x. A [simpler version in vLLM](https://arxiv.org/abs/2612.00989) gives 1.83x to 1.93x. These figures are against the same looped model decoding one token at a time, not against a standard model.
- **Cache compression.** Caches from different loops are similar. [Looped Latent Attention](https://arxiv.org/abs/2607.15456) compresses Huginn's cache 32x with little loss when scored on given text. Long generation is harder: at 4x, Ouro-1.4B falls from 0.74 to 0.66 on MATH-500 even after extra training. [LoopVQ](https://arxiv.org/abs/2611.05304) raises peak throughput by up to 6.1x. Dory1.0 and Dory2.0 can keep only the last loop's cache.
- **Sharing a cache is not free.** On a pointer-chasing task with *k* hops, a cache frozen before the first loop needs at least *k* loops, against about $\log_2(k+1)$ when it is refreshed ([proof](https://arxiv.org/abs/2612.12433)). One scheme that keeps every loop's cache only for recent tokens left [most answers unfinished](https://arxiv.org/abs/2610.34436) on Ouro-1.4B.
- **Serving systems** now schedule single loops. When requests ask for different depths, [LoopServe](https://arxiv.org/abs/2612.20507) serves 1.69x as many as vLLM running every request at full depth. Much of that comes from running fewer loops.
- **Quantization** needs methods that know about loops, because errors feed back into later passes ([LoopQ](https://arxiv.org/abs/2605.16343)).

Two warnings apply. Savings from halting are often reported as average loops per token, but a batch runs until its slowest token stops, which can erase much of the gain ([source](https://arxiv.org/abs/2610.32246)). And an [audit of seven looped models on 47 devices](https://arxiv.org/abs/2611.39471) found that 94 of 280 builds ran without errors yet computed wrong answers.

## 4.7 Loops and written reasoning do different jobs

Writing out a chain of thought and looping both add compute at inference, and theory separates them: loops suit deterministic computation that can run in parallel, while sampled chains of thought suit approximate search ([source](https://arxiv.org/abs/2505.19245)). They also combine. LoopCoder-v2 with two loops gains a further 26.9 points on LiveCodeBench when it also writes out its reasoning.

A loop should not be read as a reasoning step. In open looped models, a later loop keeps the top prediction and strengthens it for 42% to 68% of generated tokens, and replaces it for only 3% to 22%. In that study, longer written reasoning improves accuracy more than extra loops do at equal compute, although loops let the model write less for the same accuracy ([source](https://arxiv.org/abs/2612.25599)). Newer methods can reverse this: choosing loops per token beats the unlooped model's best AIME score by about 3.4 points at equal compute ([source](https://arxiv.org/abs/2609.35748)).

Reinforcement learning needs adjusting too. Standard methods reward only the final state. [Spreading the reward over all loops](https://arxiv.org/abs/2602.10520) raises Ouro-2.6B by 10.9% on math benchmarks compared with GRPO. Token counts need a control run as well: a looped 27B model writes 50% fewer thinking tokens than its pretrained version, but [so does the same post-training without a loop](https://arxiv.org/abs/2612.35102).

## 4.8 Loops work on knowledge; they do not store more of it

Shared layers hold no extra facts. [Ouro's controlled experiments](https://arxiv.org/abs/2510.25741) attribute its gains to using knowledge better, not to holding more. Running a model past its training depth [can help reasoning but hurts knowledge](https://arxiv.org/abs/2609.36636). When a model can choose token by token, it [sends arithmetic and symbols through the looped path](https://arxiv.org/abs/2605.30202) and ordinary words through the wide one.

More loops also do not combine stored facts by themselves. Ouro and Huginn [fail two-step questions](https://arxiv.org/abs/2612.17704) that require it, because each loop starts again from the prompt instead of building on the last answer. This looks like a training problem more than a hard limit. Models trained from scratch [can learn to combine facts](https://arxiv.org/abs/2604.07822), and with an added consistency objective, a small model trained on at most two steps [reaches 99.92% accuracy at 2,048 steps](https://arxiv.org/abs/2612.15632) on a synthetic task.

The practical lesson is to pair loops with something that stores: experts, [memory banks](https://arxiv.org/abs/2603.08391), retrieval, or a long context.

## 4.9 Looping may help most when a task refines one answer

Several papers suggest this explanation. It fits most results outside language, but not all:

- **3D reconstruction** gains clearly. [LoopMap](https://arxiv.org/abs/2612.10865) leads other methods on average across 23 datasets, and [Déjà View](https://arxiv.org/abs/2605.30215) beats the same model with separate weights for each step.
- **Image generation** is mixed. [Looped-DiT](https://arxiv.org/abs/2609.40305) beats a model 6.5 times larger on several text-to-image benchmarks, while Loo-P is worse than its baseline at generating images by class.
- **Supervised image classification** gains nothing in [one compute-matched study](https://arxiv.org/abs/2502.07503), although language does, and an image-text model gains 0.7 points on ImageNet.
- **Driving** shows the pattern inside one system: looping helps perception and trajectory generation and slightly hurts trajectory scoring, perhaps because scoring mixes several different judgments ([LoopDrive](https://arxiv.org/abs/2612.06316)).
- **Robots and agents** benefit when steps depend on each other. Some manipulation tasks go from 0% to over 90% success between one and four loops ([RD-VLA](https://arxiv.org/abs/2602.07845)), and [multi-step tool use](https://arxiv.org/abs/2608.18171) generally improves with depth.
- **RNA modeling:** [Eco-RNA](https://arxiv.org/abs/2610.13106) beats a 40B model on a fitness benchmark with 500 times fewer parameters.

Puzzles need care. Compact models such as HRM and TRM do well on Sudoku and mazes, but [one analysis](https://arxiv.org/abs/2601.10679) finds that HRM behaves more like repeated guessing than step-by-step reasoning, and a [classical energy model](https://arxiv.org/abs/2611.17309) solves 99.996% of Sudoku-Extreme after 42 milliseconds of training. Such puzzles say little about scaling.

## 4.10 Safety depends on the loop count

A looped model is really a family of models, one per depth, and they do not behave alike.

- **Shallow can be unsafe.** At half depth, Ouro-1.4B-Thinking keeps 89% of its math accuracy but helps with harmful requests 5.3 times as often ([source](https://arxiv.org/abs/2610.15218)). Safety training at full depth only leaves Ouro-1.4B with a 12.4% attack success rate at one loop, against at most 1.5% at two to four ([source](https://arxiv.org/abs/2612.32260)).
- **Too deep breaks down.** At 16 loops instead of 4, Ouro-1.4B still refuses 72.0% of harmful requests on paper, but coherent refusals fall from 71.0% to 7.5% because the output degenerates ([source](https://arxiv.org/abs/2612.18672)).
- **Attacks cross depths.** An attack built at one depth can work at another ([source](https://arxiv.org/abs/2610.10625)).
- **Text may not show the work.** A modified Dory 4B solved 44% to 45% of 91 arithmetic programs when unrelated text was forced in as its reasoning, and 16 of 91 when it wrote its own meaningless text. The released Dory did not learn this under the same training. The study covers one model and one seed, and the hidden states stayed readable ([source](https://arxiv.org/abs/2612.32448)).

Training at random depths restores refusals across depths in the first of these studies. Safety tests should cover every depth a model can run at, not just the default.

# 5. Where to read more

The [full list](../../catalog.md) has every paper by topic. These are good entry points for each question.

**What can loops compute?** They can [emulate a general computer](https://arxiv.org/abs/2301.13196) and match standard transformers at in-context learning with [under 10% of the parameters](https://arxiv.org/abs/2311.12424). They [generalize to longer inputs](https://arxiv.org/abs/2409.15647) when the loop count adapts to the length. A *k*-layer model looped *L* times [can match a *kL*-layer one](https://arxiv.org/abs/2502.17416) on many reasoning tasks. For one family of looped networks, [fewer stored modules can be offset by proportionally more calls](https://arxiv.org/abs/2612.29078) if the calls are spread suitably.

**How are large looped models trained?**

| Model | Size | Training tokens | Loops |
|--------|-------|-----|---------|
| [Huginn](https://arxiv.org/abs/2502.05171) | 3.5B | 0.8T | about 32 on average in training; free at inference |
| [Ouro](https://arxiv.org/abs/2510.25741) | 1.4B and 2.6B | 7.7T | 4, with learned halting |
| [LoopCoder-v2](https://arxiv.org/abs/2606.18023) | 7B | 18T | 2, in parallel |
| [Loopie](https://arxiv.org/abs/2607.16051) | 20B with 2B active | 3.5T | 2, layer by layer |
| [Nanbeige4.2-3B](https://arxiv.org/abs/2607.22083) | 3B | 28T | 2 |
| [Dory1.0-4B](https://arxiv.org/abs/2611.03998) | 4B | 6T | chosen at inference |

The [model directory](../../models.md) covers more releases, with licenses. For the design space, see [Towards Looped Models Done Right](https://arxiv.org/abs/2610.23036) and [How to Loop Your Transformer](https://arxiv.org/abs/2610.40325). For state passed between tokens as well as loops, see [Recurloop](https://arxiv.org/abs/2612.03907).

**How can a model choose its own depth?** [Mixture-of-Recursions](https://arxiv.org/abs/2507.10524) routes each token to its own depth, [Think-at-Hard](https://arxiv.org/abs/2511.08577) loops only on the 7% of tokens that need it, and [LoopFormer](https://arxiv.org/abs/2602.11451) trains short and long runs to agree. Read [the study of what halting heads really save](https://arxiv.org/abs/2610.32246) alongside them.

**What happens inside the loop?** Start with [a probing study of Huginn](https://arxiv.org/abs/2507.02199), which finds little readable reasoning in its hidden states. [The Jacobian lens study](https://arxiv.org/abs/2609.01924) shows that Ouro largely rebuilds its state in every loop. [Observable Patterns Are Not Explanations](https://arxiv.org/abs/2606.12689) explains why such evidence needs controls.

**Can hidden reasoning replace written reasoning?** [Coconut](https://arxiv.org/abs/2412.06769) started the line. [LOTUS](https://arxiv.org/abs/2606.31779) is the first latent method to match written reasoning at 3B, and is 2.5 to 6.9 times faster in the thinking phase, but it needs written reasoning as training data.

# 6. Open problems

1. **More than two loops at scale.** LOOM's gains at four and five loops are at 700M. In October, a [looped mixture-of-experts model](https://arxiv.org/abs/2610.23036) that stores 75% fewer parameters beat a 112-layer standard one on two benchmarks at equal compute and stayed competitive on others. Nothing comparable exists at frontier size.
2. **The full bill.** Few papers report training time, inference latency, memory, and energy together. Without all four, a win on one can hide a loss on another.
3. **Why looping helps when it does.** In mixture-of-experts models of up to 3B parameters, [LoopTitan](https://arxiv.org/abs/2611.34821) traces the gain to network shape and learning rate, not to reused weights. Nobody has run the same control at larger sizes, for other recipes, or on downstream tasks.
4. **Halting that saves time in practice.** Gains must survive batched generation.
5. **Better uses of the same compute.** Running the last loop twice in parallel [beat adding another loop](https://arxiv.org/abs/2612.04683) in 11 of 12 settings at 150M to 500M parameters. Spending compute on [longer internal sequences](https://arxiv.org/abs/2607.08186) is another rival that has been tested above 100B. Direct comparisons are missing.
6. **Oversight of hidden reasoning.** Text may not show the computation, and tools for reading hidden states depend heavily on the layer and method used.

# 7. What is known about GPT-6 Astra

In September 2026, The Information reported that GPT-6 Astra uses recurrent depth. We could not read the original. [Fortune](https://fortune.com/2026/09/03/reports-openais-astra-model-uses-a-new-more-efficient-ai-architecture-alarms-ai-safety-experts-who-worry-the-method-makes-models-harder-to-control/) wrote that the method covers part of the model, and that OpenAI researchers said its use was limited so that reasoning stays legible. OpenAI's chief scientist, Jakub Pachocki, wrote that the depth of computation of its current frontier models, "including Astra, is within a factor of two of GPT-4" ([quoted here](https://www.lesswrong.com/posts/LaR7joZu4QyaM7hqq/recurrent-kv-cache-sharing-may-undermine-the-bounded-depth)). OpenAI has published no further architectural details. The points below are inference from public papers.

- If the reports are right, the closest public recipe at large scale is a mixture-of-experts model that loops some of its layers a few times. A depth within twice GPT-4's is consistent with a small number of loops.
- Two loops is not a barrier that OpenAI must have broken. Sequential models often stop gaining after two loops at equal compute, but better designs go further.
- Several groups reached usable versions of this idea between July and September 2026, so no single paper explains the timing.

# 8. Conclusion

Looping is now a real option for training language models, with clear conditions. Its best results at equal training compute are in mixture-of-experts models with two or a few loops, though a standard model of the same shape may do as well. It also shows promise in tasks that refine one answer. Plain looping does not make a dense model cheaper to train, it does not add knowledge, and it moves cost to inference.

For anyone building with it, three habits prevent most mistakes: state what is held equal in every comparison, measure latency and memory on the target hardware, and test accuracy and safety at every loop count the model can run.

# Appendix A: Common misreadings

| Claim | What the source shows |
|----------|---------------|
| Huginn beats its baseline "with the same 800B tokens" | The baseline saw 180B tokens. At an equal 180B, Huginn scores 53.62 against 46.42 on ARC-E ([source](https://arxiv.org/abs/2502.05171)) |
| Huginn "performs like a 50B model" | It uses as much compute per token as one. Its scores are close to OLMo-7B ([source](https://arxiv.org/abs/2502.05171)) |
| "Two loops are enough and three always hurt" | LoopCoder-v2 tested one parallel design. Among sequential models at equal compute, SMELT also does best with two loops, while LOOM does best with four or five ([source](https://arxiv.org/abs/2610.01153)) |
| Loopie wins "at the same compute" | At the same training time. It uses 42% more nominal FLOPs, and its inference cost is not reported ([source](https://arxiv.org/abs/2607.16051)) |
| Looping without training makes models much stronger | Gains are at most 2.6 points and often under 1, and small distilled models can lose accuracy ([source](https://arxiv.org/abs/2605.23872)) |
| "Mixture-of-Recursions wins at smaller model sizes" | "Smaller" there means fewer stored parameters. At the smallest scale, 135M, it trails the standard model ([source](https://arxiv.org/abs/2507.10524)) |
| Recurloop is "2.39x more efficient than a transformer" | The comparison is with a plain looped model ([source](https://arxiv.org/abs/2612.03907)) |
| RINS adds "2 points on ImageNet at equal compute" | It adds 0.7 points at equal compute. The larger gain matches training examples instead ([source](https://arxiv.org/abs/2502.07503)) |
| "Looping halves the number of thinking tokens" | In that study, the same post-training without a loop saves even more ([source](https://arxiv.org/abs/2612.35102)) |

# Appendix B: What changed since the first edition

The first edition was dated September 6, 2026, with updates in November and December. It remains available in [release v2026.12.23.1](https://github.com/asimfish/awesome_loop_transformer/tree/v2026.12.23.1/survey).

| September view | View now |
|---|---|
| Looping has passed the test of equal compute | Several mixture-of-experts recipes win, but the network's shape may explain the gain; plain dense models still tend to lose |
| Two loops is the answer under a fixed budget | Two is the most common choice; better designs gain from three to five |
| Retrofitting is nearly free | Gains are real, but they shrink or vanish once compute is counted |
| Inference cost splits into latency, memory, and quantization | Speculative decoding from early loops is now the main answer |
| Loops complement written reasoning | Still true, and a loop is not a reasoning step |
| Tools have not caught up | Looped models run in vLLM and SGLang; correctness on small devices is the new concern |
| Safety was not covered | Safety varies with depth and must be tested at each one |

Two figures were also corrected. Gains from gated looping of Qwen3-4B continue at four loops; three is the authors' choice for cost. Loopie passes its baseline after about 600B tokens, not 800B.

# Appendix C: Method and sources

- **Papers.** The collection comes from arXiv searches repeated through December 24, 2026, and from public reading lists. It has 658 entries. This survey cites the ones that bear most directly on its conclusions.
- **Numbers.** They come from the cited paper's abstract or full text, or from a model card where one is linked. The five core papers and every paper on the comparison page were checked in full text.
- **Limits.** Most sources are preprints by the authors of the method being tested. None of the published results are reproduced here. The introduction reports a small experiment of our own.

# Appendix D: Glossary

| Term | Meaning |
|---|---|
| Effective depth | Stored layers times loops: the number of layers actually run |
| Input injection | Showing the original input to the model again on every loop |
| Truncated backpropagation | Computing gradients through only the last few loops, to save memory |
| Halting | Deciding during inference when to stop looping |
| KV cache | Stored attention keys and values from earlier tokens; by default, looped models keep one per loop |
| MoE (mixture of experts) | A layer with many sub-networks, of which each token uses a few. "20B with 2B active" gives the total and the used size |
| Equal FLOPs, equal training time | Two ways to match training compute. Savings from memory show up only in the second |
| Fixed point | A state that another loop would leave unchanged |
| Parallel loop transformer | A design where loops for different tokens run at the same time, using the previous token's state |
| Speculative decoding | Guessing several tokens cheaply, then checking them together with the full model |
| Latent reasoning | Computation in hidden states instead of written steps |

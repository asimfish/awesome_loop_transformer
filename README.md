<p align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="Awesome Loop Transformer" width="540">
  </picture></a>
</p>

<p align="center">Papers, open models, and guides on transformers that run the same layers more than once.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="catalog.md"><img src="https://img.shields.io/badge/papers-658-17675d" alt="658 papers"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/updated-2026--12--24-17675d" alt="Updated 2026-12-24"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC_BY_4.0-596d75" alt="License: CC BY 4.0"></a>
</p>

<p align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><b>Search the papers</b></a> · <a href="guide.md">Introduction</a> · <a href="CONTRIBUTING.md">Contribute</a> · <a href="README_zh.md">Chinese guide</a>
</p>

A **looped transformer** applies the same layers several times to the same tokens. Depth, and therefore computation, can grow without adding parameters, and some models let you choose the number of loops at inference. The idea is also called recurrent depth, a universal transformer, or recursive reasoning.

<picture>
  <source media="(max-width: 540px)" srcset="assets/overview-mobile.svg">
  <img src="assets/overview.svg" alt="Animation: the input passes through the same three layers several times. The hidden state loops back each time, and the next-word prediction becomes more certain." width="100%">
</picture>

## What's inside

- **[Introduction](guide.md)**: the idea in ten minutes, with a small experiment you can run.
- **[Paper browser](https://asimfish.github.io/awesome_loop_transformer/)**: search 658 papers by title, author, or topic, and read the abstracts. There is also a [plain list](catalog.md).
- **[Does looping win?](evidence.md)** 31 comparisons with standard transformers, with what each one holds equal.
- **[Survey](survey/en/survey_en.md)**: what the research shows so far, in ten takeaways, and what is still open.
- **[Open models and tools](models.md)**: 25 releases, with loop counts and licenses.
- **[Blog posts](blogs.md)**: 13 explainers and hands-on tests, with what to keep in mind about each.
- **[Slides](slides/beamer/loop_transformer_slides.pdf)**: a ready-made talk.
- **Data**: [CSV](data/papers.csv), [JSON](data/library.json), [BibTeX](data/papers.bib), and an [Atom feed](https://asimfish.github.io/awesome_loop_transformer/feed.xml) of new papers.

## Recent findings

As of December 2026. Figures are the authors' own.

- **Looping is in mainstream models.** [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) runs the middle 12 of its 24 layers three times.
- **It can win at equal compute, but not always.** [Looped mixture-of-experts models](https://arxiv.org/abs/2611.34276) of 69B and 51B parameters beat matched baselines. A [controlled study](https://arxiv.org/abs/2611.34821) at up to 3B traces such gains to the network's shape, not to reused weights.
- **Inference is catching up.** [LoopMax](https://arxiv.org/abs/2612.11533) uses early loops to draft tokens and reports a 9.9x average speedup over autoregressive decoding.
- **A loop is not a reasoning step.** In open models, a later loop [replaces only 3% to 22%](https://arxiv.org/abs/2612.25599) of generated tokens.
- **Safety depends on loop count.** Alignment trained only at full depth can be [weakest at a single loop](https://arxiv.org/abs/2612.32260).

The [survey](survey/en/survey_en.md) has the details, and the [changelog](CHANGELOG.md) lists what was added.

## Five papers to read first

1. **[Universal Transformers](https://arxiv.org/abs/1807.03819)** (ICLR, 2019). A shared transformer block with optional adaptive computation time. [Code](https://github.com/tensorflow/tensor2tensor) · [Notes](reports/en/01_universal_transformers.md)
2. **[Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171)** (arXiv, 2025-02). Recurrent-depth pretraining with a variable amount of latent computation at inference. [Code](https://github.com/seal-rg/recurrent-pretraining) · [Notes](reports/en/02_recurrent_depth_huginn.md)
3. **[Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872)** (arXiv, 2026-05). A training-free route to repeated computation in a pretrained transformer. [Notes](reports/en/03_training_free_looped.md)
4. **[LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023)** (arXiv, 2026-06). Parallel looping for coding models, with explicit compute and latency trade-offs. [Model](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) · [Notes](reports/en/04_loopcoder_v2.md)
5. **[Loop the Loopies!](https://arxiv.org/abs/2607.16051)** (arXiv, 2026-07). Studies loop granularity and mixture-of-experts models under matched training budgets. [Model](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [Notes](reports/en/05_loop_the_loopies.md)

## Popular papers

Ranked by citations from the other papers in this collection, which shows influence in this field better than total counts do. See the [full rankings](popular.md), including the top papers in each topic.

| Most cited in the field | Rising this year | New and noticed |
| --- | --- | --- |
| [Huginn](https://arxiv.org/abs/2502.05171) | [Parcae](https://arxiv.org/abs/2604.12946) | [Looped-DiT](https://arxiv.org/abs/2609.40305) |
| [Universal Transformers](https://arxiv.org/abs/1807.03819) | [LoopFormer](https://arxiv.org/abs/2602.11451) | [Towards Looped Models Done Right, Part I](https://arxiv.org/abs/2610.23036) |
| [Ouro](https://arxiv.org/abs/2510.25741) | [How Much Is One Recurrence Worth?](https://arxiv.org/abs/2604.21106) | [LoopAhead](https://arxiv.org/abs/2610.21594) |
| [Reasoning with Latent Thoughts](https://arxiv.org/abs/2502.17416) | [SMELT](https://arxiv.org/abs/2609.01343) | [Towards Looped Models Done Right, Part II](https://arxiv.org/abs/2610.06833) |
| [Adaptive Computation Time](https://arxiv.org/abs/1603.08983) | [Memory-Efficient Looped Transformer](https://arxiv.org/abs/2605.07721) | [Closing the Loop](https://arxiv.org/abs/2610.00673) |

## Papers by topic

Each topic links to its full list. The papers on the right are good starting points.

| Topic | Papers | Start with |
| --- | ---: | --- |
| [Foundations](catalog.md#foundations-precursors) | 36 | [Adaptive Computation Time](https://arxiv.org/abs/1603.08983) · [Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) · [ALBERT](https://arxiv.org/abs/1909.11942) |
| [Theory](catalog.md#theory-expressivity-icl-length-generalization) | 59 | [Programmable computers](https://arxiv.org/abs/2301.13196) · [Learning algorithms](https://arxiv.org/abs/2311.12424) · [Length generalization](https://arxiv.org/abs/2409.15647) |
| [Pretraining at scale](catalog.md#scaled-pretraining) | 80 | [Huginn](https://arxiv.org/abs/2502.05171) · [Ouro](https://arxiv.org/abs/2510.25741) · [SMELT](https://arxiv.org/abs/2609.01343) |
| [Tiny recursive reasoners](catalog.md#tiny-recursive-reasoners) | 83 | [HRM](https://arxiv.org/abs/2506.21734) · [TRM](https://arxiv.org/abs/2510.04871) · [Equilibrium Reasoners](https://arxiv.org/abs/2605.21488) |
| [Stable training](catalog.md#stability-training-theory) | 28 | [Fixed-Point Reasoners](https://arxiv.org/abs/2606.18206) · [Loop-μP](https://arxiv.org/abs/2606.18524) · [Loop-count schedules](https://arxiv.org/abs/2611.29704) |
| [Retrofitting trained models](catalog.md#retrofitting-training-free) | 35 | [Retrofitted Recurrence](https://arxiv.org/abs/2511.07384) · [LoopRes](https://arxiv.org/abs/2611.31094) · [There Is No Free Loop](https://arxiv.org/abs/2610.42030) |
| [Post-training and RL](catalog.md#post-training-rl-for-looped-models) | 22 | [Rewarding latent trajectories](https://arxiv.org/abs/2602.10520) · [LoopRPT](https://arxiv.org/abs/2603.19714) · [Safety across depths](https://arxiv.org/abs/2610.10625) |
| [Fast inference](catalog.md#efficiency-latency-kv-cache-quantization) | 74 | [Parallel samplers](https://arxiv.org/abs/2510.14961) · [LoopMax](https://arxiv.org/abs/2612.11533) · [LoopVQ](https://arxiv.org/abs/2611.05304) |
| [Adaptive depth](catalog.md#adaptive-computation-halting) | 31 | [Mixture-of-Recursions](https://arxiv.org/abs/2507.10524) · [LoopFormer](https://arxiv.org/abs/2602.11451) · [Do halting heads save compute?](https://arxiv.org/abs/2610.32246) |
| [Interpretability and safety](catalog.md#interpretability-latent-dynamics) | 44 | [Mechanistic analysis](https://arxiv.org/abs/2604.11791) · [Decoding Huginn](https://arxiv.org/abs/2507.02199) · [Do loops count as steps?](https://arxiv.org/abs/2612.25599) |
| [Vision, robotics, and science](catalog.md#applications-cross-modal) | 129 | [Déjà View](https://arxiv.org/abs/2605.30215) · [Looped-DiT](https://arxiv.org/abs/2609.40305) · [Recurrent-Depth VLA](https://arxiv.org/abs/2602.07845) |
| [Surveys](catalog.md#surveys) | 7 | [Latent chain of thought](https://arxiv.org/abs/2505.16782) · [Architecture to inference](https://arxiv.org/abs/2611.35712) · [A Survey of Looped Transformers](https://doi.org/10.6084/m9.figshare.35397742) |
| [Related latent reasoning](catalog.md#related-latent-reasoning-beyond-looping) | 30 | [Coconut](https://arxiv.org/abs/2412.06769) · [PonderLM](https://arxiv.org/abs/2505.20674) · [Pause tokens](https://arxiv.org/abs/2310.02226) |

## Contributing

Know a missing paper, or found a mistake? [Open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose), or send a pull request: one command adds a paper from its arXiv ID. The [contribution guide](CONTRIBUTING.md) explains how, and [starter tasks](https://github.com/asimfish/awesome_loop_transformer/contribute) are a good way in.

## Citation

```bibtex
@misc{awesome_loop_transformer_2026,
  title = {Awesome Loop Transformer},
  author = {{Repository contributors}},
  year = {2026},
  url = {https://github.com/asimfish/awesome_loop_transformer}
}
```

Text and data are available under [CC BY 4.0](LICENSE), and code under the MIT License. Papers and third-party software keep their own licenses.

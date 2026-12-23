<h1 align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="Awesome Loop Transformer" width="540">
  </picture></a>
</h1>

<p align="center">Papers, open models, and guides on transformers that run the same layers more than once.</p>

<div align="center">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Papers](https://img.shields.io/badge/papers-647-17675d)](#catalog) [![Updated](https://img.shields.io/badge/updated-2026--12--23-17675d)](CHANGELOG.md) [![Validate](https://github.com/asimfish/awesome_loop_transformer/actions/workflows/validate.yml/badge.svg)](https://github.com/asimfish/awesome_loop_transformer/actions/workflows/validate.yml) [![License: CC BY 4.0](https://img.shields.io/badge/license-CC_BY_4.0-596d75)](LICENSE)

**[Paper browser](https://asimfish.github.io/awesome_loop_transformer/)** · [What's new](#whats-new) · [Core readings](#core-readings) · [Does looping win?](evidence.md) · [Catalog](#catalog) · [Open models](models.md) · [Contribute](CONTRIBUTING.md) · [Chinese guide](README_zh.md)

</div>

A **looped transformer** applies the same layers several times to the same tokens. Depth, and therefore computation, can grow without adding parameters, and some models let you choose the number of loops at inference. The idea is also called recurrent depth, a universal transformer, or recursive reasoning.

<picture>
  <source media="(max-width: 540px)" srcset="assets/overview-mobile.svg">
  <img src="assets/overview.svg" alt="Input passes through the same three layers r times, feeding the hidden state back each time, before the output." width="100%">
</picture>

## Start here

| Your goal | Resource |
| --- | --- |
| Understand the field | [Reading guide](guide.md), then the [survey](survey/en/survey_en.md) |
| Read the essentials | [Five core papers](#core-readings) with detailed notes |
| Decide whether looping helps | [Matched comparisons](evidence.md) with standard transformers |
| Find a specific method | [Paper browser](https://asimfish.github.io/awesome_loop_transformer/#library) with search, filters, and abstracts |
| Run or train a looped model | [Open models and tools](models.md) |
| Present the topic | [English slides](slides/beamer/loop_transformer_slides.pdf) |
| Reuse the collection | [CSV](data/papers.csv) · [JSON](data/library.json) · [BibTeX](data/papers.bib) |
| Follow new papers | [Atom feed](https://asimfish.github.io/awesome_loop_transformer/feed.xml) |

The browser also works offline: clone the repository and open `index.html`.

## What's new

**2026-12-22.** 312 papers added: 175 first posted since November 6 and 137 earlier papers that the collection had missed. All figures below are reported by the cited authors.

- **Looping has reached widely used and very large models.** Inkling 2 Mini runs the middle 12 of its 24 layers three times, and MiMiMo adds a second pass to a 700B-parameter mixture-of-experts model for 0.74% more parameters. [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Variable-loop checkpoint](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) · [MiMiMo](https://arxiv.org/abs/2612.13385)
- **Pretraining gains hold under matched budgets.** Looped mixture-of-experts models with 69B and 51B parameters beat budget-matched baselines by 1.16 and 2.29 points on average across four benchmarks. [Looped MoE scaling](https://arxiv.org/abs/2611.34276) · [Recurloop](https://arxiv.org/abs/2612.03907) · [Mixture-of-Loops](https://arxiv.org/abs/2611.34923)
- **Early loops can draft for the full model.** With this form of speculative decoding, LoopMax reports a 9.9x average speedup over autoregressive decoding. [LoopMax](https://arxiv.org/abs/2612.11533) · [LoopCache](https://arxiv.org/abs/2611.24301) · [LoopServe](https://arxiv.org/abs/2612.20507)
- **A loop is not a reasoning step.** In pretrained models, a later loop usually sharpens the existing prediction and replaces it for only 3% to 22% of generated tokens. [Do loops count as steps?](https://arxiv.org/abs/2612.25599) · [Depth without composition](https://arxiv.org/abs/2612.17704)
- **Safety depends on depth.** Alignment can be weakest at the shallowest, cheapest loop count. [Depth-shallow alignment](https://arxiv.org/abs/2612.32260) · [Reasoning under a cover text](https://arxiv.org/abs/2612.32448) · [Refusal recovery](https://arxiv.org/abs/2612.26922)
- **Theory prices loops against parameters.** In multi-stage looped ReLU networks, fewer stored modules can be offset by proportionally more calls. [Parameter-computation frontiers (ICLR 2027)](https://arxiv.org/abs/2612.29078) · [Fixed-point training](https://arxiv.org/abs/2611.31513)
- **Pretrained vision models gain from looping too.** LoopMap loops a 3D reconstruction model and outperforms feedforward and optimization-based baselines on average across 23 datasets. [LoopMap](https://arxiv.org/abs/2612.10865) · [LoopVGGT](https://arxiv.org/abs/2611.38227)

See the [changelog](CHANGELOG.md) for earlier updates.

## Core readings

Start with these five, in order.

| | Paper | Why read it | Links |
| ---: | --- | --- | --- |
| 1 | **[Universal Transformers](https://arxiv.org/abs/1807.03819)**<br>ICLR, 2019 | A shared transformer block with optional adaptive computation time. | [Code](https://github.com/tensorflow/tensor2tensor) · [Notes](reports/en/01_universal_transformers.md) · [PDF](https://arxiv.org/pdf/1807.03819) |
| 2 | **[Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171)**<br>arXiv, 2025-02 | Recurrent-depth pretraining with a variable amount of latent computation at inference. | [Code](https://github.com/seal-rg/recurrent-pretraining) · [Notes](reports/en/02_recurrent_depth_huginn.md) · [PDF](https://arxiv.org/pdf/2502.05171) |
| 3 | **[Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872)**<br>arXiv, 2026-05 | A training-free route to repeated computation in a pretrained transformer. | [Notes](reports/en/03_training_free_looped.md) · [PDF](https://arxiv.org/pdf/2605.23872) |
| 4 | **[LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023)**<br>arXiv, 2026-06 | Parallel looping for coding models, with explicit compute and latency trade-offs. | [Model](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) · [Notes](reports/en/04_loopcoder_v2.md) · [PDF](https://arxiv.org/pdf/2606.18023) |
| 5 | **[Loop the Loopies!](https://arxiv.org/abs/2607.16051)**<br>arXiv, 2026-07 | Studies loop granularity and mixture-of-experts models under matched training budgets. | [Notes](reports/en/05_loop_the_loopies.md) · [PDF](https://arxiv.org/pdf/2607.16051) |

## Catalog

647 unique entries, each listed once under its primary topic, newest first. Preprints show the month they were first posted; published papers show the venue year.

| Area | Entries | Topics |
| --- | ---: | --- |
| [Foundations & theory](#foundations-theory) | 92 | [Foundations & Precursors](#foundations-precursors) (34), [Theory: Expressivity, ICL & Length Generalization](#theory-expressivity-icl-length-generalization) (58) |
| [Architectures & pretraining](#architectures-pretraining) | 162 | [Scaled Pretraining](#scaled-pretraining) (79), [Tiny Recursive Reasoners](#tiny-recursive-reasoners) (83) |
| [Training & adaptation](#training-adaptation) | 83 | [Stability & Training Theory](#stability-training-theory) (28), [Retrofitting & Training-Free](#retrofitting-training-free) (33), [Post-Training & RL for Looped Models](#post-training-rl-for-looped-models) (22) |
| [Inference & efficiency](#inference-efficiency) | 105 | [Efficiency: Latency, KV Cache & Quantization](#efficiency-latency-kv-cache-quantization) (74), [Adaptive Computation & Halting](#adaptive-computation-halting) (31) |
| [Analysis & applications](#analysis-applications) | 168 | [Interpretability & Latent Dynamics](#interpretability-latent-dynamics) (43), [Applications & Cross-Modal](#applications-cross-modal) (125) |
| [Surveys & related reasoning](#surveys-related-reasoning) | 37 | [Surveys](#surveys) (7), [Related: Latent Reasoning Beyond Looping](#related-latent-reasoning-beyond-looping) (30) |

<a id="foundations-theory"></a>

### Foundations & theory

Early architectures, expressivity, and generalization.

<a id="foundations-precursors"></a>

#### Foundations & Precursors

Universal Transformers, adaptive computation, deep equilibrium models, and early weight sharing.

<details>
<summary>View 34 entries</summary>

- [Universal Transformers](https://arxiv.org/abs/1807.03819) (ICLR, 2019) · [Code](https://github.com/tensorflow/tensor2tensor) · [Notes](reports/en/01_universal_transformers.md) · [PDF](https://arxiv.org/pdf/1807.03819)
- [Implicit Language Models are RNNs: Balancing Parallelization and Expressivity](https://arxiv.org/abs/2502.07827) (arXiv, 2025-02) · [Code](https://github.com/microsoft/implicit_languagemodels)
- [Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA](https://arxiv.org/abs/2410.20672) (ICLR, 2025)
- [On Logical Extrapolation for Mazes with Recurrent and Implicit Networks](https://arxiv.org/abs/2410.03020) (arXiv, 2024-10) · [Code](https://github.com/mines-opt-ml/maze-extrapolation)
- [MoEUT: Mixture-of-Experts Universal Transformers](https://arxiv.org/abs/2405.16039) (NeurIPS, 2024) · [Code](https://github.com/RobertCsordas/moeut)
- [Adaptive recurrent vision performs zero-shot computation scaling to unseen difficulty levels](https://arxiv.org/abs/2311.06964) (NeurIPS, 2023)
- [Boosting Inference Efficiency: Unleashing the Power of Parameter-Shared Pre-trained Language Models](https://arxiv.org/abs/2310.12818) (EMNLP Findings, 2023)
- [CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](https://arxiv.org/abs/2310.10845) (ICLR, 2025)
- [Adaptivity and Modularity for Efficient Generalization Over Task Complexity](https://arxiv.org/abs/2310.08866) (arXiv, 2023-10)
- [Sparse Universal Transformer](https://arxiv.org/abs/2310.07096) (EMNLP, 2023) · [Code](https://github.com/shawntan/SUT)
- [Revisiting Implicit Models: Sparsity Trade-offs Capability in Weight-tied Model for Vision Tasks](https://arxiv.org/abs/2307.08013) (arXiv, 2023-07)
- [Learning to Solve Constraint Satisfaction Problems with Recurrent Transformer](https://arxiv.org/abs/2307.04895) (ICLR, 2023)
- [Path Independent Equilibrium Models Can Better Exploit Test-Time Computation](https://arxiv.org/abs/2211.09961) (NeurIPS, 2022)
- [MiniALBERT: Model Distillation via Parameter-Efficient Recursive Transformers](https://arxiv.org/abs/2210.06425) (arXiv, 2022-10) · [Code](https://github.com/nlpie-research/MiniALBERT)
- [End-to-end Algorithm Synthesis with Recurrent Networks: Logical Extrapolation Without Overthinking](https://arxiv.org/abs/2202.05826) (NeurIPS, 2022) · [Code](https://github.com/aks2203/deep-thinking)
- [Recurrent Vision Transformer for Solving Visual Reasoning Problems](https://arxiv.org/abs/2111.14576) (arXiv, 2021-11)
- [Sliced Recursive Transformer](https://arxiv.org/abs/2111.05297) (ECCV, 2022) · [Code](https://github.com/szq0214/SReT)
- [On Training Implicit Models](https://arxiv.org/abs/2111.05177) (NeurIPS, 2021)
- [The Devil is in the Detail: Simple Tricks Improve Systematic Generalization of Transformers](https://arxiv.org/abs/2108.12284) (EMNLP, 2021)
- [Recurrent multiple shared layers in Depth for Neural Machine Translation](https://arxiv.org/abs/2108.10417) (arXiv, 2021-08)
- [PonderNet: Learning to Ponder](https://arxiv.org/abs/2107.05407) (ICML Workshop, 2021)
- [Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks](https://arxiv.org/abs/2106.04537) (NeurIPS, 2021) · [Code](https://github.com/aks2203/easy-to-hard)
- [Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/abs/2104.06022) (arXiv, 2021-04)
- [The Uncanny Similarity of Recurrence and Depth](https://arxiv.org/abs/2102.11011) (arXiv, 2021-02)
- [Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](https://arxiv.org/abs/2101.00234) (EMNLP Findings, 2021) · [Code](https://github.com/machelreid/subformer)
- [Multiscale Deep Equilibrium Models](https://arxiv.org/abs/2006.08656) (NeurIPS, 2020) · [Code](https://github.com/locuslab/mdeq)
- [Depth-Adaptive Transformer](https://arxiv.org/abs/1910.10073) (ICLR, 2020)
- [ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942) (ICLR, 2020) · [Code](https://github.com/google-research/ALBERT)
- [Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) (NeurIPS, 2019) · [Code](https://github.com/locuslab/deq)
- [Recurrent Stacking of Layers for Compact Neural Machine Translation Models](https://arxiv.org/abs/1807.05353) (arXiv, 2018-07)
- [Recurrent Relational Networks](https://arxiv.org/abs/1711.08028) (NeurIPS, 2018)
- [Adaptive Computation Time for Recurrent Neural Networks](https://arxiv.org/abs/1603.08983) (arXiv, 2016-03)
- [Neural GPUs Learn Algorithms](https://arxiv.org/abs/1511.08228) (ICLR, 2016) · [Code](https://github.com/openai/neural-gpu)
- [Deeply-Recursive Convolutional Network for Image Super-Resolution](https://arxiv.org/abs/1511.04491) (CVPR, 2016)

</details>

<a id="theory-expressivity-icl-length-generalization"></a>

#### Theory: Expressivity, ICL & Length Generalization

What looped models can represent, learn in context, and extrapolate to.

<details>
<summary>View 58 entries</summary>

- [When Looping Breaks Benign Overfitting: Spectral Sharpening and Statistical Overthinking in Looped Transformers](https://arxiv.org/abs/2612.33405) (arXiv, 2026-12) · [Code](https://github.com/haonan-xiao/looped-overthinking)
- [How Much Can Loops Replace Parameters? Sharp Parameter-Computation Frontiers for Looped Neural Networks](https://arxiv.org/abs/2612.29078) (ICLR, 2027)
- [PoFormer: Recurrent Pointer Addressing for Length Generalization](https://arxiv.org/abs/2612.19518) (NeurIPS Workshop, 2026)
- [When Do Two Hops Suffice?Learning Reusable Composition in Looped Transformers](https://arxiv.org/abs/2612.15632) (arXiv, 2026-12)
- [Depth Is Not Enough: Compositional Generalization in Looped Transformers](https://arxiv.org/abs/2612.12889) (arXiv, 2026-12)
- [Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers](https://arxiv.org/abs/2612.12433) (arXiv, 2026-12)
- [What Makes Recurrence Generalize Across Lengths?](https://arxiv.org/abs/2611.29171) (NeurIPS Workshop, 2026)
- [How Depth Growth and Looping Shape In-Context Learning in Language Models](https://arxiv.org/abs/2610.31421) (arXiv, 2026-10)
- [PAR: Progress-Aligned Recurrence for Length Generalization in State Tracking](https://arxiv.org/abs/2610.27628) (arXiv, 2026-10)
- [Internalizing Chain-of-thought into Looped Transformers](https://arxiv.org/abs/2610.25998) (arXiv, 2026-10)
- [Looped GNNs Beyond Fixed Depth: Graph Size Generalization and Parameter-Efficient Adaptation](https://arxiv.org/abs/2610.24112) (arXiv, 2026-10)
- [Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction](https://arxiv.org/abs/2610.19552) (arXiv, 2026-10)
- [Learning to Extrapolate in Depth with Looped Transformers](https://arxiv.org/abs/2610.14456) (arXiv, 2026-10)
- [Recurrent Looped Transformer](https://arxiv.org/abs/2610.07591) (arXiv, 2026-10) · [Code](https://github.com/yifanzhang-pro/recurrent-looped-tranformer)
- [Universal interpolation for deep residual self-attention networks](https://arxiv.org/abs/2610.01981) (arXiv, 2026-10) · [Code](https://github.com/sibyllema/attention_universality)
- [Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers](https://arxiv.org/abs/2609.33144) (arXiv, 2026-09) · [Code](https://github.com/jialiang19/looped-transformer-mechanism-lengthGen)
- [Statistical Gains from Looped Estimation under Parameter Budgets](https://arxiv.org/abs/2609.25778) (arXiv, 2026-09)
- [Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers](https://arxiv.org/abs/2608.31067) (arXiv, 2026-08)
- [When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers](https://arxiv.org/abs/2607.20594) (arXiv, 2026-07) · [Code](https://github.com/tongmd/recurrent-circuits)
- [DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning](https://arxiv.org/abs/2607.00341) (arXiv, 2026-07)
- [Adaptive Recurrent Message Passing for Test Time Computing on Graphs](https://arxiv.org/abs/2606.22462) (ICML, 2026) · [Code](https://github.com/sunjss/AdaR)
- [Repeated Shared Access Enables Grokking, but Edit Propagation Depends on an Addressable Memory](https://arxiv.org/abs/2606.20737) (arXiv, 2026-06)
- [Looped Transformers with Layer Normalization Provably Learn the Power Method](https://arxiv.org/abs/2606.00605) (arXiv, 2026-05)
- [Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation](https://arxiv.org/abs/2605.30757) (arXiv, 2026-05)
- [Length Generalization with Log-Depth Recurrent Units](https://arxiv.org/abs/2605.26035) (arXiv, 2026-05)
- [Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics](https://arxiv.org/abs/2605.07277) (arXiv, 2026-05)
- [Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent](https://arxiv.org/abs/2605.06609) (arXiv, 2026-05)
- [Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999) (arXiv, 2026-04) · [Code](https://github.com/che-shr-cat/utm-jax)
- [Stability and Generalization in Looped Transformers](https://arxiv.org/abs/2604.15259) (NeurIPS, 2026) · [Code](https://github.com/ashlab11/generalization)
- [Loom: A Scalable Analytical Neural Computer Architecture](https://arxiv.org/abs/2604.08816) (arXiv, 2026-04) · [Code](https://github.com/mkturkcan/Loom)
- [Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/abs/2604.07822) (COLM, 2026) · [Code](https://github.com/OSU-NLP-Group/Loop-Think-Generalize)
- [Thinking Deeper, Not Longer: Memory-Efficient Latent Chain-of-Thought with Depth-Recurrent Transformers for Compositional Generalization](https://arxiv.org/abs/2603.21676) (arXiv, 2026-03) · [Code](https://github.com/hhchen1105/Depth-Recurrent-Transformer)
- [SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion](https://arxiv.org/abs/2602.11698) (arXiv, 2026-02)
- [Beyond What Seems Necessary: Hidden Gains from Scaling Training-Time Reasoning Length under Outcome Supervision](https://arxiv.org/abs/2602.00927) (arXiv, 2026-01)
- [Energy-Entropy Regularization: The True Power of Minimal Looped Transformers](https://arxiv.org/abs/2601.09588) (arXiv, 2026-01)
- [Context-Free Recognition with Transformers](https://arxiv.org/abs/2601.01754) (arXiv, 2026-01)
- [Unlocking Out-of-Distribution Generalization in Transformers via Recursive Latent Space Reasoning](https://arxiv.org/abs/2510.14095) (arXiv, 2025-10) · [Code](https://github.com/Awni00/algorithmic-generalization-transformer-architectures)
- [On the Reasoning Abilities of Masked Diffusion Language Models](https://arxiv.org/abs/2510.13117) (arXiv, 2025-10)
- [What Makes Looped Transformers Perform Better Than Non-Recursive Ones](https://arxiv.org/abs/2510.10089) (arXiv, 2025-10)
- [Expressive Power of Implicit Models: Rich Equilibria and Test-Time Scaling](https://arxiv.org/abs/2510.03638) (arXiv, 2025-10) · [Code](https://github.com/liujl11git/IMP-Power)
- [Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory and Test-Time Compute Scaling](https://arxiv.org/abs/2508.16745) (arXiv, 2025-08) · [Code](https://github.com/RodkinIvan/associative-recurrent-memory-transformer)
- [Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws](https://arxiv.org/abs/2506.18233) (arXiv, 2025-06)
- [When and How Unlabeled Data Provably Improve In-Context Learning](https://arxiv.org/abs/2506.15329) (arXiv, 2025-06)
- [To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers](https://arxiv.org/abs/2505.19245) (arXiv, 2025-05)
- [Transformers Learn to Implement Multi-step Gradient Descent with Chain of Thought](https://arxiv.org/abs/2502.21212) (ICLR, 2025)
- [Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416) (ICLR, 2025)
- [Hyper-SET: Designing Transformers via Hyperspherical Energy Minimization](https://arxiv.org/abs/2502.11646) (arXiv, 2025-02) · [Code](https://github.com/huyunzhe/hyper-set)
- [Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers](https://arxiv.org/abs/2501.10688) (arXiv, 2025-01)
- [On the Role of Depth and Looping for In-Context Learning with Task Diversity](https://arxiv.org/abs/2410.21698) (arXiv, 2024-10)
- [Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent](https://arxiv.org/abs/2410.11268) (AISTATS, 2025)
- [Looped ReLU MLPs May Be All You Need as Practical Programmable Computers](https://arxiv.org/abs/2410.09375) (AISTATS, 2025)
- [Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?](https://arxiv.org/abs/2410.08292) (ICML, 2024)
- [On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](https://arxiv.org/abs/2410.01405) (ICML, 2025) · [Code](https://github.com/kevin671/tmlt)
- [Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647) (ICLR, 2025) · [Code](https://github.com/UW-Madison-Lee-Lab/looped-tf)
- [AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures](https://arxiv.org/abs/2402.13572) (TMLR, 2025) · [Code](https://github.com/chuanyang-Zheng/Algoformer)
- [Simulation of Graph Algorithms with Looped Transformers](https://arxiv.org/abs/2402.01107) (ICML, 2024) · [Code](https://github.com/watcl-lab/graphalgosimulation)
- [Looped Transformers are Better at Learning Learning Algorithms](https://arxiv.org/abs/2311.12424) (ICLR, 2024) · [Code](https://github.com/Leiay/looped_transformer)
- [Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196) (ICML, 2023) · [Code](https://github.com/jysohn1108/Looped-Transformer)

</details>

[Back to the catalog](#catalog)

<a id="architectures-pretraining"></a>

### Architectures & pretraining

Recurrent depth at scale and compact recursive models.

<a id="scaled-pretraining"></a>

#### Scaled Pretraining

Recurrent-depth language models trained from scratch, including looped mixture-of-experts.

<details>
<summary>View 79 entries</summary>

- [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171) (arXiv, 2025-02) · [Code](https://github.com/seal-rg/recurrent-pretraining) · [Notes](reports/en/02_recurrent_depth_huginn.md) · [PDF](https://arxiv.org/pdf/2502.05171)
- [LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023) (arXiv, 2026-06) · [Model](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) · [Notes](reports/en/04_loopcoder_v2.md) · [PDF](https://arxiv.org/pdf/2606.18023)
- [Loop the Loopies!](https://arxiv.org/abs/2607.16051) (arXiv, 2026-07) · [Notes](reports/en/05_loop_the_loopies.md) · [PDF](https://arxiv.org/pdf/2607.16051)
- [OmegaLoop: Towards Scalable Deep Looping in Language Models](https://arxiv.org/abs/2612.35519) (arXiv, 2026-12)
- [HelixLoop: Scaling Looped Transformers with Loop Transition Blocks](https://arxiv.org/abs/2612.24497) (arXiv, 2026-12)
- [Orthogonal Looped Transformer](https://arxiv.org/abs/2612.24410) (arXiv, 2026-12)
- [Graph-Looped Transformer](https://arxiv.org/abs/2612.23876) (arXiv, 2026-12) · [Code](https://github.com/michaelchen-lab/graph-looped-transformers)
- [DeltaLoop: Controlling Residual Writes in Looped Transformers](https://arxiv.org/abs/2612.22671) (arXiv, 2026-12)
- [Nanbeige4.3-3B: Effective On-Policy Distillation for Strong Compact Agents](https://arxiv.org/abs/2612.22025) (arXiv, 2026-12)
- [Decoupling Sequence Reading from Target-Selective Latent Recurrence via Asymmetric Two-Sweep Modelin](https://arxiv.org/abs/2612.23081) (arXiv, 2026-12)
- [Light the Corners: Slot-Memories Control Information Highways over Loops](https://arxiv.org/abs/2612.19736) (arXiv, 2026-12)
- [Scaling Looped Language Models: Regularization and Efficiency in Depth](https://arxiv.org/abs/2612.13385) (arXiv, 2026-12)
- [CED-Loop: Depth Looping for Memory-Bound Decoder Inference](https://arxiv.org/abs/2612.07005) (arXiv, 2026-12)
- [Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models](https://arxiv.org/abs/2612.04683) (arXiv, 2026-12)
- [Recurloop Transformer: Superposition Across Depth and Tokens](https://arxiv.org/abs/2612.03907) (arXiv, 2026-12) · [Code](https://github.com/zgcagi/Recurloop)
- [MoTA: Moment-Tilted Attention for Looped Transformers](https://arxiv.org/abs/2611.39477) (arXiv, 2026-11)
- [Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals](https://arxiv.org/abs/2611.36567) (arXiv, 2026-11)
- [Mixture-of-Loops Transformer](https://arxiv.org/abs/2611.34923) (arXiv, 2026-11) · [Code](https://github.com/hustvl/MoLT)
- [Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation](https://arxiv.org/abs/2611.34276) (arXiv, 2026-11) · [Code](https://github.com/lxi01766/Scaling-Looped-MoE-Language-Models-under-Matched-Budgets-Information-Flow-and-Parameter-Allocation)
- [InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers](https://arxiv.org/abs/2611.22426) (arXiv, 2026-11)
- [Loopback Transformer: Towards a Unified View of Residual Looped Transformers](https://arxiv.org/abs/2611.07226) (arXiv, 2026-11) · [Code](https://github.com/yancyou/Loopback)
- [Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](https://arxiv.org/abs/2611.06206) (BabyLM, 2026)
- [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/abs/2611.05234) (arXiv, 2026-11) · [Code](https://github.com/OSU-NLP-Group/ARLoop)
- [Dory1.0-4B: A Looped Normalized-GPT](https://arxiv.org/abs/2611.03998) (arXiv, 2026-11)
- [UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute](https://arxiv.org/abs/2610.41720) (arXiv, 2026-10)
- [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325) (arXiv, 2026-10)
- [Think Twice: The Metis-1.6 Technical Report](https://arxiv.org/abs/2610.37903) (arXiv, 2026-10) · [Model](https://huggingface.co/Lernex)
- [StateLoop: Persistent State for Looped Transformers](https://arxiv.org/abs/2610.35544) (arXiv, 2026-10)
- [Accordion: Elastic-Depth Inference via Fixed-Prefix Layer Looping](https://arxiv.org/abs/2610.32492) (arXiv, 2026-10)
- [Asymmetric Looped Transformers: Fixed Global Representations for an Iterative Decoder](https://arxiv.org/abs/2610.28489) (arXiv, 2026-10)
- [Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation](https://arxiv.org/abs/2610.26030) (arXiv, 2026-10) · [Code](https://github.com/xjxyys/Truncate-or-Not)
- [Block Recursive Transformers for Structured Parameter Sharing](https://arxiv.org/abs/2610.24998) (EMNLP Findings, 2026) · [Code](https://aim-skku.github.io/BRT/)
- [Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://arxiv.org/abs/2610.23036) (arXiv, 2026-10) · [Code](https://github.com/ifm-ai/xllm-loop)
- [Causal Latent Workspaces for Looped Transformers](https://arxiv.org/abs/2610.22796) (arXiv, 2026-10) · [Code](https://github.com/izaznov/causal-latent-workspace-transformer)
- [LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation](https://arxiv.org/abs/2610.19975) (arXiv, 2026-10) · [Code](https://github.com/lcqysl/LatentLoop)
- [One Model to Loop Them All: Elastic Latent Recurrence for Language Models](https://arxiv.org/abs/2610.12582) (arXiv, 2026-10)
- [Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](https://arxiv.org/abs/2610.01153) (arXiv, 2026-10)
- [Closing the Loop: Practical Training Recipes for Looped Language Models](https://arxiv.org/abs/2610.00673) (arXiv, 2026-09)
- [Scaling Laws for Looped Mixture of Experts](https://arxiv.org/abs/2609.40316) (arXiv, 2026-09)
- [What Makes Recurrence Effective in Looped Language Models?](https://arxiv.org/abs/2609.36636) (arXiv, 2026-09)
- [How to Loop MoE: Flatten the Experts, Untie the Attention](https://arxiv.org/abs/2609.35751) (arXiv, 2026-09) · [Code](https://github.com/SR-A-W/how-to-loop-moe)
- [Trading Depth for Time in Recurrent Transformers](https://arxiv.org/abs/2609.21605) (arXiv, 2026-09)
- [How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents](https://arxiv.org/abs/2609.19107) (arXiv, 2026-09) · [Code](https://github.com/qlabs-eng/scaling-exponents)
- [MoRE: Mixture of Reused Experts](https://arxiv.org/abs/2609.18176) (COLM, 2026) · [Code](https://github.com/EricQiu6/MoRE)
- [Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling](https://arxiv.org/abs/2609.09691) (arXiv, 2026-09)
- [SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://arxiv.org/abs/2609.01343) (arXiv, 2026-09)
- [Squeezing More from Limited Data with Recursive Transformers](https://arxiv.org/abs/2608.26973) (arXiv, 2026-08)
- [Allocating Recurrent Compute in Looped Language Models](https://arxiv.org/abs/2608.18230) (arXiv, 2026-08)
- [Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation](https://arxiv.org/abs/2608.15062) (arXiv, 2026-08) · [Code](https://github.com/Amr-Hegazy1/gated-recurrent-transformer)
- [Mimir: A Sub-2B Hierarchical Reasoning Model Trained on Permissible Data Punches Above Its Weight Class](https://arxiv.org/abs/2608.13517) (arXiv, 2026-08)
- [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/abs/2607.22083) (arXiv, 2026-07)
- [Mobius Learning: Cyclic Depth Folding in Transformers](https://arxiv.org/abs/2607.17843) (arXiv, 2026-07)
- [Hidden Decoding at Scale: Latent Computation Scaling for Large Language Models](https://arxiv.org/abs/2607.08186) (arXiv, 2026-07) · [Code](https://github.com/Tencent/Sequential-Hidden-Decoding)
- [CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield](https://arxiv.org/abs/2606.31796) (arXiv, 2026-06)
- [Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](https://arxiv.org/abs/2606.16825) (arXiv, 2026-06) · [Code](https://github.com/epfml/looped-moe)
- [LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](https://arxiv.org/abs/2606.04438) (arXiv, 2026-06)
- [CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability](https://arxiv.org/abs/2606.01495) (arXiv, 2026-05) · [Code](https://github.com/ccapps42/CART)
- [A Dual-Path Architecture for Scaling Compute and Capacity in LLMs](https://arxiv.org/abs/2605.30202) (arXiv, 2026-05)
- [Latent Recurrent Transformer: Architecture Exploration, Training Strategies, and Scaling Behavior](https://arxiv.org/abs/2605.26797) (arXiv, 2026-05)
- [Looped Diffusion Language Models](https://arxiv.org/abs/2605.26106) (arXiv, 2026-05)
- [HRM-Text: Efficient Pretraining Beyond Scaling](https://arxiv.org/abs/2605.20613) (arXiv, 2026-05) · [Code](https://github.com/sapientinc/HRM-Text)
- [Reshape and Recur: Improving SSMs with Input Reshaping and Depth Recurrence](https://arxiv.org/abs/2605.16048) (arXiv, 2026-05)
- [Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165) (arXiv, 2026-05) · [Code](https://github.com/ml-ryanlee/looped-moe-scaling)
- [Hyperloop Transformers](https://arxiv.org/abs/2604.21254) (arXiv, 2026-04)
- [How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://arxiv.org/abs/2604.21106) (NeurIPS, 2026) · [Code](https://github.com/kschwethelm/looped-lm-scaling)
- [Hierarchical vs. Flat Iteration in Shared-Weight Transformers](https://arxiv.org/abs/2604.14442) (arXiv, 2026-04)
- [Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946) (arXiv, 2026-04) · [Code](https://github.com/sandyresearch/parcae)
- [Associative-State Universal Transformers: Sparse Retrieval Meets Structured Recurrence](https://arxiv.org/abs/2604.25930) (arXiv, 2026-04)
- [Universal YOCO for Efficient Depth Scaling](https://arxiv.org/abs/2604.01220) (arXiv, 2026-04)
- [Sparse Growing Transformer: Training-Time Sparse Depth Allocation via Progressive Attention Looping](https://arxiv.org/abs/2603.23998) (arXiv, 2026-03) · [Code](https://github.com/YaoChen0203/Sparse-Growing-Transformer)
- [Adaptive Loops and Memory in Transformers: Think Harder or Know More?](https://arxiv.org/abs/2603.08391) (ICLR Workshop, 2026)
- [Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation](https://arxiv.org/abs/2603.04971) (arXiv, 2026-03)
- [Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves](https://arxiv.org/abs/2601.21582) (NeurIPS, 2026)
- [VersatileFFN: Achieving Parameter Efficiency in LLMs via Adaptive Wide-and-Deep Reuse](https://arxiv.org/abs/2512.14531) (arXiv, 2025-12) · [Code](https://github.com/huawei-noah/noah-research/tree/master/VersatileFFN)
- [Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741) (arXiv, 2025-10) · [Code](https://ouro-llm.github.io)
- [Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2510.24824) (arXiv, 2025-10)
- [MeSH: Memory-as-State-Highways for Recursive Transformers](https://arxiv.org/abs/2510.07739) (ICLR, 2026) · [Code](https://github.com/LivingFutureLab/MeSH)
- [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://arxiv.org/abs/2502.13181) (arXiv, 2025-02) · [Code](https://github.com/eldor-fozilov/ringformer)
- [Recursive Inference Scaling: A Winning Path to Scalable Inference in Language and Multimodal Systems](https://arxiv.org/abs/2502.07503) (arXiv, 2025-02)

</details>

<a id="tiny-recursive-reasoners"></a>

#### Tiny Recursive Reasoners

HRM, TRM, and other compact models that refine an answer recursively.

<details>
<summary>View 83 entries</summary>

- [Clocked HRM: A Two-Timescale Hierarchical Reasoning Model](https://arxiv.org/abs/2612.20623) (arXiv, 2026-12)
- [Adaptive Supervision Helps Tiny Recursive Models Learn Better](https://arxiv.org/abs/2612.19383) (arXiv, 2026-12)
- [Diagnosing Outer Step Computation in Tiny Recursive Models](https://arxiv.org/abs/2612.19236) (arXiv, 2026-12) · [Code](https://github.com/usafhulk/trm-outer-step-swaps)
- [Scaling Latent Width: Dynamic-Width Looped Transformers for Non-Monotonic Constraint Satisfaction](https://arxiv.org/abs/2612.14915) (arXiv, 2026-12)
- [Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering](https://arxiv.org/abs/2612.08401) (arXiv, 2026-12)
- [EvoReasoner: Geometry Guided Expert Specialization for Recursive Reasoning](https://arxiv.org/abs/2612.04990) (arXiv, 2026-12)
- [When Wrong Answers Remain Unsettled: Failure Dynamics in Recurrent Reasoners](https://arxiv.org/abs/2611.28971) (arXiv, 2026-11)
- [R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction](https://arxiv.org/abs/2611.28774) (IEEE TVT, 2026)
- [Simpler Tiny Recursive Models](https://arxiv.org/abs/2611.23677) (arXiv, 2026-11)
- [Proximal Targets: Training Looped Refiners on Problems with Many Correct Answers](https://arxiv.org/abs/2611.22737) (arXiv, 2026-11)
- [Classical Energies Learn to Reason 1,000x Faster than Looped Models](https://arxiv.org/abs/2611.17309) (arXiv, 2026-11) · [Code](https://github.com/Prefrontal-AI/CRAM)
- [Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model](https://arxiv.org/abs/2611.08977) (arXiv, 2026-11) · [Code](https://github.com/wwillchen/ebr)
- [Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control](https://arxiv.org/abs/2610.33288) (arXiv, 2026-10)
- [Nested Shared-Operator Recursion on ARC-AGI-1: An Empirical Study of HRM, TRM and URM](https://arxiv.org/abs/2610.26666) (arXiv, 2026-10) · [Code](https://github.com/saraneri01/fractal-recursion)
- [RTSM: Adapting Recursive Models to Multivariate Time-Series Classification](https://arxiv.org/abs/2610.23353) (arXiv, 2026-10)
- [Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction](https://arxiv.org/abs/2610.23302) (arXiv, 2026-10)
- [Tiny Recursive Message Passing](https://arxiv.org/abs/2610.18649) (arXiv, 2026-10) · [Code](https://github.com/rel-int/TRMP)
- [Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners](https://arxiv.org/abs/2610.18547) (arXiv, 2026-10) · [Code](https://github.com/icsearch/ICS)
- [Looped Reasoning Finishes Earlier Than You Think](https://arxiv.org/abs/2610.18174) (arXiv, 2026-10) · [Code](https://github.com/camail-official/Quotient_Recurrent_Reasoner_QRR)
- [Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning](https://arxiv.org/abs/2610.16427) (arXiv, 2026-10) · [Code](https://github.com/MaximeILL/GAR)
- [RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem](https://arxiv.org/abs/2610.15106) (NeurIPS Workshop, 2026)
- [Knowledge transfer between simple discrete worlds](https://arxiv.org/abs/2610.15081) (arXiv, 2026-10)
- [Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM](https://arxiv.org/abs/2610.13660) (BNAIC/BeNeLearn, 2026) · [Code](https://github.com/AdrienDeliege/arc-training-budgets)
- [Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals](https://arxiv.org/abs/2610.11570) (arXiv, 2026-10)
- [Invariant-Measure Reasoners: Stable Representations for Latent Reasoning](https://arxiv.org/abs/2610.10996) (arXiv, 2026-10)
- [Think Before You Paint: Recursive Latent Reasoning for Diffusion Models](https://arxiv.org/abs/2610.09876) (arXiv, 2026-10)
- [Random Recursive Models](https://arxiv.org/abs/2610.00541) (arXiv, 2026-09)
- [What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling](https://arxiv.org/abs/2609.39967) (arXiv, 2026-09)
- [Compute Time Scaling with Recursive Models for Combinatorial Optimization](https://arxiv.org/abs/2609.34585) (arXiv, 2026-09)
- [Reasoning on the Simplex: Geometric Fixed-Point Models](https://arxiv.org/abs/2609.33540) (arXiv, 2026-09)
- [Structured Sparse Memory for Recurrent Reasoning](https://arxiv.org/abs/2609.33270) (NeurIPS, 2026) · [Code](https://github.com/water-vapor/charm)
- [Stream Recursion Model (SRM)](https://arxiv.org/abs/2609.28809) (arXiv, 2026-09)
- [When Recursive Models Finish Computing](https://arxiv.org/abs/2609.26487) (arXiv, 2026-09)
- [Thinking with Looped Flows](https://arxiv.org/abs/2609.11801) (arXiv, 2026-09)
- [DART: Distributional Adversarial Recurrent Training for Algorithm Learning](https://arxiv.org/abs/2609.05988) (arXiv, 2026-09)
- [Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning](https://arxiv.org/abs/2609.01449) (NeurIPS Workshop, 2026)
- [Dissecting Hierarchical Reasoning Models: A Mechanistic Study](https://arxiv.org/abs/2609.22197) (arXiv, 2026-08) · [Code](https://github.com/LeoRodrigues05/HRM)
- [Evaluating Tiny Recursive Models Across Training for Code Generation](https://arxiv.org/abs/2608.29376) (CASCON, 2026)
- [Steering Recurrent Reasoners at Inference Time with Readout Feedback](https://arxiv.org/abs/2608.24136) (arXiv, 2026-08)
- [BDH-CQ: In-Context Learning with Recurrent Latent Reasoning](https://arxiv.org/abs/2608.09888) (arXiv, 2026-08) · [Code](https://github.com/pathwaycom/arc-task-gen)
- [Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework](https://arxiv.org/abs/2608.08113) (arXiv, 2026-08)
- [Recursive Vision Language Models for General Symbolic Reasoning](https://arxiv.org/abs/2608.01534) (arXiv, 2026-08)
- [TraceViT: Grounded Trace Supervision for Visual Abstract Reasoning](https://arxiv.org/abs/2607.29586) (arXiv, 2026-07) · [Code](https://github.com/LiuBinnan/TraceViT)
- [Energy-guided Recursive Model](https://arxiv.org/abs/2607.10128) (arXiv, 2026-07) · [Code](https://github.com/Machine-learning-and-complex-systems/ERM)
- [G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models](https://arxiv.org/abs/2607.02491) (arXiv, 2026-07)
- [Flow Reasoning Models: Turning Flows Into Efficient Recurrent Reasoners](https://arxiv.org/abs/2606.29150) (arXiv, 2026-06) · [Code](https://github.com/helblazer811/Flow-Reasoning-Models)
- [Slots, Transitions, Loops: Learning Composable World Models for ARC](https://arxiv.org/abs/2606.12316) (arXiv, 2026-06)
- [When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning](https://arxiv.org/abs/2606.03741) (ICML Workshop, 2026)
- [Tiny Recursive Models for Solving the J2-Perturbed Lambert Problem](https://arxiv.org/abs/2606.00895) (arXiv, 2026-05) · [Code](https://github.com/MinduliW/TRCLambert)
- [CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models](https://arxiv.org/abs/2605.28919) (arXiv, 2026-05) · [Code](https://github.com/MistyozAI/CosmicFish-HRM)
- [Boosting Inference with Guided Reasoning: Stochastic Exploration for Recursive Models](https://arxiv.org/abs/2605.25230) (NeurIPS, 2026) · [Code](https://github.com/digiLab-ai/bigr)
- [FastTab: A Fast Table Recognizer with a Tiny Recursive Module and 1D Transformers](https://arxiv.org/abs/2605.22422) (arXiv, 2026-05) · [Code](https://github.com/hamdilaziz/FastTab)
- [Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](https://arxiv.org/abs/2605.21488) (ICML, 2026) · [Code](https://github.com/locuslab/EqR)
- [Interaction Locality in Hierarchical Recursive Reasoning](https://arxiv.org/abs/2605.20784) (arXiv, 2026-05)
- [Probabilistic Tiny Recursive Model](https://arxiv.org/abs/2605.19943) (arXiv, 2026-05) · [Code](https://github.com/amins01/ptrm)
- [Generative Recursive Reasoning](https://arxiv.org/abs/2605.19376) (arXiv, 2026-05) · [Code](https://github.com/ahn-ml/gram-release)
- [One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](https://arxiv.org/abs/2605.17811) (NeurIPS, 2026) · [Code](https://github.com/juchengshen/air)
- [Lattice Deduction Transformers](https://arxiv.org/abs/2605.08605) (arXiv, 2026-05) · [Code](https://github.com/lcrh/lattice-deduction-transformers)
- [One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](https://arxiv.org/abs/2604.18839) (arXiv, 2026-04) · [Code](https://github.com/wwwwwwwwz/DenoisingRecursionModels)
- [LASER: Low-Rank Activation SVD for Efficient Recursion](https://arxiv.org/abs/2604.17224) (ICLR Workshop, 2026)
- [C-voting: Confidence-Based Test-Time Voting without Explicit Energy Functions](https://arxiv.org/abs/2604.13521) (arXiv, 2026-04)
- [Dynamical Systems Theory Behind a Hierarchical Reasoning Model](https://arxiv.org/abs/2603.22871) (arXiv, 2026-03)
- [Vision Tiny Recursion Model (ViTRM): Parameter-Efficient Image Classification via Recursive State Refinement](https://arxiv.org/abs/2603.19503) (arXiv, 2026-03)
- [Parameter-Efficient Quality Estimation via Frozen Recursive Models](https://arxiv.org/abs/2603.14593) (EACL Workshop, 2026) · [Code](https://github.com/surrey-nlp/TRMQE)
- [Tiny Autoregressive Recursive Models](https://arxiv.org/abs/2603.08082) (arXiv, 2026-03) · [Code](https://github.com/pauliusrauba/autoregressive-TRM)
- [Recursive Inference Machines for Neural Reasoning](https://arxiv.org/abs/2603.05234) (arXiv, 2026-03)
- [Form Follows Function: Recursive Stem Model](https://arxiv.org/abs/2603.15641) (arXiv, 2026-03) · [Code](https://github.com/navidivan/rsm)
- [Symbol-Equivariant Recurrent Reasoning Models](https://arxiv.org/abs/2603.02193) (arXiv, 2026-03) · [Code](https://github.com/ml-jku/SE-RRM)
- [Tiny Recursive Reasoning with Mamba-2 Attention Hybrid](https://arxiv.org/abs/2602.12078) (ICLR Workshop, 2026)
- [Speed is Confidence](https://arxiv.org/abs/2601.19085) (arXiv, 2026-01) · [Code](https://github.com/rekursiv-ai/sic)
- [Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models](https://arxiv.org/abs/2601.10679) (arXiv, 2026-01) · [Code](https://github.com/renrua52/hrm-mechanistic-analysis)
- [Tab-TRM: Tiny Recursive Model for Insurance Pricing on Tabular Data](https://arxiv.org/abs/2601.07675) (arXiv, 2026-01)
- [Tiny Recursive Control: Iterative Reasoning for Efficient Optimal Control](https://arxiv.org/abs/2512.16824) (arXiv, 2025-12)
- [Universal Reasoning Model](https://arxiv.org/abs/2512.14693) (arXiv, 2025-12) · [Code](https://github.com/UbiquantAI/URM)
- [Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](https://arxiv.org/abs/2512.11847) (arXiv, 2025-12) · [Code](https://github.com/AntonioRoye/TinyRecursiveModels)
- [Latent Reasoning in TRMs is Secretly a Policy Improvement Operator](https://arxiv.org/abs/2511.16886) (arXiv, 2025-11) · [Code](https://github.com/machinestein/Deep-Improvement-Supervision)
- [Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](https://arxiv.org/abs/2511.08653) (arXiv, 2025-11) · [Code](https://github.com/Kaleemullahqasim/CGAR)
- [Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/abs/2511.02886) (arXiv, 2025-11)
- [HRM-Agent: Training a recurrent reasoning model in dynamic environments using reinforcement learning](https://arxiv.org/abs/2510.22832) (arXiv, 2025-10)
- [Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871) (arXiv, 2025-10) · [Code](https://github.com/SamsungSAILMontreal/TinyRecursiveModels)
- [Exploring the Hierarchical Reasoning Model for Small Natural-Image Classification Without Augmentation](https://arxiv.org/abs/2510.03598) (arXiv, 2025-10)
- [Hierarchical Reasoning Models: Perspectives and Misconceptions](https://arxiv.org/abs/2510.00355) (arXiv, 2025-09)
- [Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734) (arXiv, 2025-06) · [Code](https://github.com/sapientinc/HRM)

</details>

[Back to the catalog](#catalog)

<a id="training-adaptation"></a>

### Training & adaptation

Stable optimization, retrofitting, and reinforcement learning.

<a id="stability-training-theory"></a>

#### Stability & Training Theory

Residual scaling, fixed points, optimizers, and loop schedules.

<details>
<summary>View 28 entries</summary>

- [Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model](https://arxiv.org/abs/2612.14712) (arXiv, 2026-12)
- [Rectifying Latent Dynamics inside Looped Transformers](https://arxiv.org/abs/2611.37814) (arXiv, 2026-11)
- [When Gradient Disagreement Improves Prediction in Looped Networks](https://arxiv.org/abs/2611.35881) (arXiv, 2026-11)
- [DuoMI: Dual Mutual Information Regularization for Expert Reuse in Looped Transformers](https://arxiv.org/abs/2611.33952) (arXiv, 2026-11)
- [How to build and train your recurrent-depth model: A fixed-point perspective](https://arxiv.org/abs/2611.31513) (arXiv, 2026-11) · [Code](https://github.com/tmpethick/sparrow)
- [Loop-Count Schedules in Looped Transformers: An Empirical Study](https://arxiv.org/abs/2611.29704) (arXiv, 2026-11) · [Code](https://github.com/kvoyager/gatedloop-transformer)
- [Circular Predictive Coding Unlocks Effective Depth](https://arxiv.org/abs/2611.27610) (arXiv, 2026-11) · [Code](https://github.com/rel-int/CircularEP)
- [Rectified Looped Transformer](https://arxiv.org/abs/2611.16265) (arXiv, 2026-11) · [Code](https://github.com/Liusuthu/Rectified-Looped-Transformer)
- [Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets](https://arxiv.org/abs/2610.38422) (arXiv, 2026-10)
- [Agreement rather than normalisation keeps depth reusable in looped language models](https://arxiv.org/abs/2610.31943) (arXiv, 2026-10)
- [How Much Gradient Does Truncated Backprop Lose in Looped Transformers?](https://arxiv.org/abs/2610.28871) (arXiv, 2026-10) · [Code](https://github.com/Aur-Shalev-Merin/lost-gradient-looped-transformers)
- [Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](https://arxiv.org/abs/2610.06833) (arXiv, 2026-10) · [Code](https://github.com/ifm-ai/xllm-loop)
- [Rotate the Loop: Blockwise Conformality for Looped Transformers](https://arxiv.org/abs/2610.14030) (NeurIPS Workshop, 2026)
- [Looped Transformers as Optimizers](https://arxiv.org/abs/2609.37379) (arXiv, 2026-09)
- [Scheduling Recursive Reasoning in Looped Transformers](https://arxiv.org/abs/2609.36653) (arXiv, 2026-09)
- [LSTM-UT and Bounded Gated Memory for Looped Transformers](https://arxiv.org/abs/2609.19521) (arXiv, 2026-09) · [Code](https://github.com/arskvnc22/lstm-ut)
- [Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth](https://arxiv.org/abs/2608.18222) (arXiv, 2026-08)
- [Looped Transformers with Source-Centered State Evolution](https://arxiv.org/abs/2607.27656) (arXiv, 2026-07)
- [DeepLoop: Depth Scaling for Looped Transformers](https://arxiv.org/abs/2607.13491) (arXiv, 2026-07)
- [The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning](https://arxiv.org/abs/2607.11116) (arXiv, 2026-07) · [Code](https://github.com/joyjeet-singh/lazy-identity-deq)
- [Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681) (arXiv, 2026-07) · [Code](https://github.com/clojure-finance/mythjure)
- [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/abs/2606.29983) (NeurIPS, 2026)
- [Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers](https://arxiv.org/abs/2606.18524) (arXiv, 2026-06)
- [Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](https://arxiv.org/abs/2606.18206) (NeurIPS, 2026) · [Code](https://github.com/nilskiKonjIzDunava/fprm)
- [Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://arxiv.org/abs/2605.26733) (ICML, 2026)
- [Solve the Loop: Attractor Models for Language and Reasoning](https://arxiv.org/abs/2605.12466) (arXiv, 2026-05) · [Code](https://github.com/jacobfa/Attractor)
- [Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797) (arXiv, 2026-05)
- [SCORE: Replacing Layer Stacking with Contractive Recurrent Depth](https://arxiv.org/abs/2603.10544) (arXiv, 2026-03)

</details>

<a id="retrofitting-training-free"></a>

#### Retrofitting & Training-Free

Adding loops to, or distilling them into and out of, pretrained models.

<details>
<summary>View 33 entries</summary>

- [Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872) (arXiv, 2026-05) · [Notes](reports/en/03_training_free_looped.md) · [PDF](https://arxiv.org/pdf/2605.23872)
- [Post-Training Loops Work in Hybrid LLMs](https://arxiv.org/abs/2612.35102) (arXiv, 2026-12)
- [Where Does Capability Go? Decomposing the Cost of Compressing LLMs into Recurrent-Depth Students](https://arxiv.org/abs/2612.34239) (arXiv, 2026-12)
- [Trading Loops for Layers: Distilling Recurrent-Depth Transformers into Feed-Forward Students](https://arxiv.org/abs/2612.26865) (arXiv, 2026-12)
- [LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine](https://arxiv.org/abs/2612.15928) (arXiv, 2026-12)
- [Evolving Loop Programs: Discovering How Frozen Transformers Should Loop](https://arxiv.org/abs/2611.41108) (arXiv, 2026-11) · [Code](https://github.com/vibe-hust/elp_code)
- [Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting](https://arxiv.org/abs/2611.38273) (arXiv, 2026-11)
- [LoopVGGT: Training-Free Looped Vision Geometry Transformers](https://arxiv.org/abs/2611.38227) (arXiv, 2026-11) · [Code](https://github.com/Visionary-Laboratory/LoopVGGT)
- [Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals](https://arxiv.org/abs/2611.31094) (arXiv, 2026-11) · [Code](https://github.com/NUS-HPC-AI-Lab/LoopRes)
- [Extending Reasoning in Typed Decision Models via Looping](https://arxiv.org/abs/2611.07736) (arXiv, 2026-11)
- [There Is No Free Loop: When Does Looping a Trained Model Pay for Its Inference Compute?](https://arxiv.org/abs/2610.42030) (arXiv, 2026-10)
- [One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models](https://arxiv.org/abs/2610.33517) (arXiv, 2026-10)
- [Dynamic System Inspired Continuous Large Language Model for AI4Science Tasks](https://arxiv.org/abs/2610.26959) (arXiv, 2026-10)
- [UpLoop: Upcycling Large Language Models with Gated Loop](https://arxiv.org/abs/2610.25004) (arXiv, 2026-10)
- [Retrofitting Recurrent Vision-Language Models from Pretrained Backbones](https://arxiv.org/abs/2610.22075) (arXiv, 2026-10) · [Code](https://madhavesdios.github.io/recurrent-vlms)
- [Decoding Looped Transformers Better for (Almost) Free](https://arxiv.org/abs/2610.02185) (arXiv, 2026-10)
- [LoopCD: Loop-wise Contrastive Decoding for Improving Reasoning in Looped Language Models](https://arxiv.org/abs/2609.24196) (EMNLP, 2026)
- [Training-Free Hidden-State Refinement for Flow-Matching Image Generators](https://arxiv.org/abs/2608.29160) (AAAI, 2027) · [Code](https://github.com/a1443356159/looped-flow-matching)
- [Recirculation](https://arxiv.org/abs/2608.17981) (arXiv, 2026-08)
- [MACRO: Markov Chain Routing of Transformer Layers](https://arxiv.org/abs/2608.05872) (arXiv, 2026-08) · [Code](https://github.com/Batorskq/MACRO)
- [Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets](https://arxiv.org/abs/2608.11233) (arXiv, 2026-07)
- [Entropy-Gated Latent Recursion](https://arxiv.org/abs/2606.16620) (arXiv, 2026-06) · [Code](https://github.com/spotai-mbzuai/neurips26-eglr)
- [Skip a Layer or Loop It? Learning Program-of-Layers in LLMs](https://arxiv.org/abs/2606.06574) (ICML, 2026) · [Code](https://github.com/tianyi-lab/PoLar)
- [LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models](https://arxiv.org/abs/2605.11011) (arXiv, 2026-05) · [Code](https://github.com/Thrillcrazyer/LoopUS)
- [Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation](https://arxiv.org/abs/2604.02051) (arXiv, 2026-04) · [Code](https://github.com/RightNow-AI/ouroboros)
- [From Growing to Looping: A Unified View of Iterative Computation in LLMs](https://arxiv.org/abs/2602.16490) (arXiv, 2026-02)
- [Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training](https://arxiv.org/abs/2602.14759) (arXiv, 2026-02)
- [Improving Recursive Transformers with Mixture of LoRAs](https://arxiv.org/abs/2512.12880) (arXiv, 2025-12)
- [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://arxiv.org/abs/2511.07384) (arXiv, 2025-11) · [Code](https://github.com/mcleish7/retrofitting-recurrence)
- [ScaleNet: Scaling up Pretrained Neural Networks with Incremental Parameters](https://arxiv.org/abs/2510.18431) (IEEE TIP, 2025)
- [Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs](https://arxiv.org/abs/2507.07996) (arXiv, 2025-07)
- [DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://arxiv.org/abs/2501.18596) (arXiv, 2025-01)
- [FlexiGPT: Pruning and Extending Large Language Models with Low-Rank Weight Sharing](https://arxiv.org/abs/2501.14713) (NAACL, 2025)

</details>

<a id="post-training-rl-for-looped-models"></a>

#### Post-Training & RL for Looped Models

Distillation, preference optimization, and reinforcement learning across depths.

<details>
<summary>View 22 entries</summary>

- [SelfLoop-RL: Separating Accuracy Gains from Token Savings in Looped Language Models](https://arxiv.org/abs/2612.28220) (arXiv, 2026-12) · [Code](https://github.com/shibing624/selfloop-rl)
- [Autonomous Self-Optimization of a Variable-Loop Transformer](https://arxiv.org/abs/2612.19950) (arXiv, 2026-12) · [Code](https://github.com/canyon-tractian/varloop-self-practice)
- [LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models](https://arxiv.org/abs/2612.12385) (arXiv, 2026-12)
- [Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://arxiv.org/abs/2612.03067) (arXiv, 2026-12) · [Code](https://github.com/DocZbs/ShallowTraining)
- [Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](https://arxiv.org/abs/2611.33468) (arXiv, 2026-11)
- [The Teacher Is Already Inside: Self-Distilling Looped Language Models Beyond Their Last Loop](https://arxiv.org/abs/2611.32452) (arXiv, 2026-11)
- [Beyond the Last Loop: Reinforcement Learning with a Teacher Extrapolated from the Model Itself](https://arxiv.org/abs/2611.31939) (arXiv, 2026-11)
- [Bridging Teacher-Student Capability Gaps with Recurrent Computation](https://arxiv.org/abs/2611.28603) (arXiv, 2026-11)
- [Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers](https://arxiv.org/abs/2611.04663) (arXiv, 2026-11)
- [ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers](https://arxiv.org/abs/2610.34427) (arXiv, 2026-10)
- [LoOPSD: On-Policy Self-Distillation with Looped Teachers](https://arxiv.org/abs/2610.18162) (arXiv, 2026-10)
- [From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers](https://arxiv.org/abs/2610.11472) (arXiv, 2026-10)
- [Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models](https://arxiv.org/abs/2610.10625) (arXiv, 2026-10)
- [Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models](https://arxiv.org/abs/2610.10623) (arXiv, 2026-10)
- [Loop Dropout: Regularizing Shared Updates in Looped Language Models](https://arxiv.org/abs/2609.34218) (arXiv, 2026-09) · [Code](https://github.com/NUS-HPC-AI-Lab/loop-dropout)
- [LoopMTP: A looped transformer guided by latent multi-token prediction](https://arxiv.org/abs/2608.03624) (arXiv, 2026-08)
- [Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](https://arxiv.org/abs/2606.31779) (arXiv, 2026-06) · [Code](https://github.com/yingfan-bot/lotus)
- [Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](https://arxiv.org/abs/2606.24898) (arXiv, 2026-06) · [Code](https://github.com/Rituraj003/readout-blind-spot)
- [Demystifying Hidden-State Recurrence: Switchable Latent Reasoning with On-Policy Reinforcement Learning](https://arxiv.org/abs/2606.13106) (EMNLP Findings, 2026) · [Code](https://github.com/LARK-AI-Lab/SWITCH)
- [LoopRPT: Reinforcement Pre-Training for Looped Language Models](https://arxiv.org/abs/2603.19714) (arXiv, 2026-03)
- [Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](https://arxiv.org/abs/2602.10520) (ICML, 2026) · [Code](https://github.com/jonwill8/RLTT)
- [Enhancing Auto-regressive Chain-of-Thought through Loop-Aligned Reasoning](https://arxiv.org/abs/2502.08482) (arXiv, 2025-02) · [Code](https://github.com/qifanyu/RELAY)

</details>

[Back to the catalog](#catalog)

<a id="inference-efficiency"></a>

### Inference & efficiency

Adaptive halting, latency, memory, and quantization.

<a id="efficiency-latency-kv-cache-quantization"></a>

#### Efficiency: Latency, KV Cache & Quantization

Speculative decoding, cache sharing, compression, and serving systems.

<details>
<summary>View 74 entries</summary>

- [Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU](https://arxiv.org/abs/2612.34918) (arXiv, 2026-12)
- [Pipelining the Loop Lattice: Exact Block-Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2612.33353) (arXiv, 2026-12)
- [Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs](https://arxiv.org/abs/2612.32117) (arXiv, 2026-12)
- [SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models](https://arxiv.org/abs/2612.26528) (arXiv, 2026-12) · [Code](https://github.com/Joey-Zhang04/SinkLoop)
- [LoopFlash: Multi-Token Self-Drafting and History Reuse for Looped Language Models](https://arxiv.org/abs/2612.26350) (arXiv, 2026-12) · [Code](https://github.com/PKU-wsyao/LoopFlash)
- [LoopDelta: Internal Bit Allocation for Cross-Loop Residual KV Codecs](https://arxiv.org/abs/2612.21564) (arXiv, 2026-12)
- [LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity](https://arxiv.org/abs/2612.20507) (arXiv, 2026-12)
- [The Cost of Pruning Looped Language Models](https://arxiv.org/abs/2612.20448) (arXiv, 2026-12)
- [Coherent Parallel Drafting for Speculative Decoding in Looped Language Models](https://arxiv.org/abs/2612.19421) (arXiv, 2026-12)
- [LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers](https://arxiv.org/abs/2612.17080) (arXiv, 2026-12)
- [MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design](https://arxiv.org/abs/2612.15467) (arXiv, 2026-12)
- [LoopDAS: Delta-Guided Activation Sparsity for Efficient Inference in Looped Language Models](https://arxiv.org/abs/2612.15005) (arXiv, 2026-12)
- [LoopMax: Aggressive Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2612.11533) (arXiv, 2026-12) · [Code](https://github.com/haiquanlu/LoopMax)
- [LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models](https://arxiv.org/abs/2612.10513) (arXiv, 2026-12)
- [GALA: Global Amortized Latent Attention for KV Cache Compression](https://arxiv.org/abs/2612.10105) (arXiv, 2026-12)
- [LoopTransX: Lossless Acceleration of Looped Transformer Decoding on Mobile NPUs](https://arxiv.org/abs/2612.08874) (arXiv, 2026-12)
- [LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs](https://arxiv.org/abs/2612.05572) (arXiv, 2026-12)
- [LoopD: Diffusion Drafting for Looped Language Models](https://arxiv.org/abs/2612.03418) (arXiv, 2026-12)
- [DLA: Decomposed Latent Attention for Looped Language Models](https://arxiv.org/abs/2612.02990) (arXiv, 2026-12)
- [Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers](https://arxiv.org/abs/2612.00989) (arXiv, 2026-12)
- [Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.40037) (arXiv, 2026-11) · [Code](https://github.com/whucs21Mzy/loopahead)
- [Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents](https://arxiv.org/abs/2611.39694) (arXiv, 2026-11) · [Code](https://github.com/ddshif/TALA)
- [Intelligence per Iteration: Auditing the Inference Cost of Looped Models on Edge Devices](https://arxiv.org/abs/2611.39471) (arXiv, 2026-11)
- [Towards One-Loop Inference for Looped Language Models](https://arxiv.org/abs/2611.37142) (arXiv, 2026-11)
- [FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](https://arxiv.org/abs/2611.34492) (arXiv, 2026-11)
- [Looped Models are Fast Multi-Token Predictors](https://arxiv.org/abs/2611.33896) (arXiv, 2026-11) · [Code](https://github.com/MisakiTaro0414/floodgates)
- [A Pipeline-Parallel System for Depth-Recurrent Models](https://arxiv.org/abs/2611.30581) (arXiv, 2026-11)
- [PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency](https://arxiv.org/abs/2611.30205) (arXiv, 2026-11)
- [One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon](https://arxiv.org/abs/2611.29092) (arXiv, 2026-11)
- [Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models](https://arxiv.org/abs/2611.25369) (arXiv, 2026-11)
- [Late Entry in Looped Language Models](https://arxiv.org/abs/2611.24576) (arXiv, 2026-11) · [Code](https://github.com/Xalp/LateComer)
- [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.24301) (arXiv, 2026-11) · [Code](https://github.com/zZzZ9zZ9/LoopCache)
- [LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2611.19896) (arXiv, 2026-11)
- [LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.19649) (arXiv, 2026-11)
- [Architectures and KV Replay for Depth-Recurrent Language Models](https://arxiv.org/abs/2611.19446) (NeurIPS Workshop, 2026)
- [Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](https://arxiv.org/abs/2611.13378) (arXiv, 2026-11)
- [Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers](https://arxiv.org/abs/2611.07211) (arXiv, 2026-11)
- [LooM: Loop-Invariant Memory for Causal Encoder-Decoder Language Models](https://arxiv.org/abs/2611.06835) (arXiv, 2026-11)
- [LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers](https://arxiv.org/abs/2611.05304) (arXiv, 2026-11) · [Code](https://github.com/mscheong01/LoopVQ)
- [What Sets the Serving Speed of Looped Language Models? Measurements and Optimizations Graded by Exactness](https://arxiv.org/abs/2611.05150) (arXiv, 2026-11)
- [LoopKV: Loop-Aware KV Cache Compression for Serving Looped Transformers](https://arxiv.org/abs/2611.04137) (arXiv, 2026-11)
- [Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](https://arxiv.org/abs/2610.41825) (arXiv, 2026-10)
- [CopyLoop: Fast Looped Transformer Decoding via Context Copying and Shallow Screening](https://arxiv.org/abs/2610.38822) (arXiv, 2026-10) · [Code](https://github.com/dualverse-ai/copyloop)
- [LoopFold: Parallelizing Recurrent Depth in Looped Transformers](https://arxiv.org/abs/2610.35556) (arXiv, 2026-10)
- [Recency Is the Wrong Axis: A Negative Result on Windowed Deepest-Plane KV Caching in Looped Language Models](https://arxiv.org/abs/2610.34436) (arXiv, 2026-10)
- [LSTM-Style Looped Transformers with Shared KV Caches](https://arxiv.org/abs/2610.33360) (arXiv, 2026-10)
- [BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing](https://arxiv.org/abs/2610.31633) (arXiv, 2026-10)
- [Dual-Slot: From Serial Loops to Parallel Slots in Language Models](https://arxiv.org/abs/2610.25086) (arXiv, 2026-10)
- [LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](https://arxiv.org/abs/2610.21594) (arXiv, 2026-10) · [Code](https://github.com/zixuan264/LoopAhead)
- [LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers](https://arxiv.org/abs/2610.16368) (arXiv, 2026-10) · [Code](https://github.com/Kishon-zzx/LoopQuant)
- [RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models](https://arxiv.org/abs/2610.13041) (arXiv, 2026-10)
- [ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals](https://arxiv.org/abs/2610.10381) (arXiv, 2026-10)
- [Hybrid Latent Attention for Looped Language Models](https://arxiv.org/abs/2610.07940) (arXiv, 2026-10)
- [Loopy: Low-Bit Quantization Framework for Looped Language Models](https://arxiv.org/abs/2610.05265) (arXiv, 2026-10)
- [The Surprising Effectiveness of Shared Memory in Looped Transformers](https://arxiv.org/abs/2610.02383) (arXiv, 2026-10)
- [A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models](https://arxiv.org/abs/2609.39277) (arXiv, 2026-09)
- [Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers](https://arxiv.org/abs/2609.34538) (arXiv, 2026-09)
- [Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness](https://arxiv.org/abs/2609.30820) (arXiv, 2026-09)
- [FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates](https://arxiv.org/abs/2609.29812) (arXiv, 2026-09) · [Code](https://github.com/Superone77/FlashLoop)
- [Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models](https://arxiv.org/abs/2609.27373) (arXiv, 2026-09) · [Code](https://github.com/tbn5pj/WISE_code)
- [Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints](https://arxiv.org/abs/2609.24042) (arXiv, 2026-09)
- [WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2609.23033) (arXiv, 2026-09) · [Code](https://github.com/summerbro-hhj/wavefront-decoding)
- [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2609.17184) (arXiv, 2026-09) · [Code](https://github.com/kaist-flexml-lab/loopspec)
- [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://arxiv.org/abs/2608.13987) (arXiv, 2026-08) · [Code](https://github.com/johnhalloran321/Nanbeige4.2-3B-mps-fix)
- [MergeOver: Post-Training Token Merging for Recursive Vision Transformers](https://arxiv.org/abs/2608.13141) (arXiv, 2026-08)
- [Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching](https://arxiv.org/abs/2608.09444) (arXiv, 2026-08) · [Code](https://github.com/kschwethelm/continuous-depth-batching)
- [Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](https://arxiv.org/abs/2607.15456) (arXiv, 2026-07)
- [CHASE: Cache-Hole-Adapted Skip Exit for Looped State-Space Language Models](https://arxiv.org/abs/2607.10110) (arXiv, 2026-07)
- [Quantizing Recursive Reasoning Models](https://arxiv.org/abs/2607.16237) (arXiv, 2026-06)
- [What Survives When You Compress a Recursive Reasoner for the Edge?](https://arxiv.org/abs/2606.26488) (arXiv, 2026-06)
- [LT2: Linear-Time Looped Transformers](https://arxiv.org/abs/2605.20670) (arXiv, 2026-05) · [Code](https://github.com/chili-lab/LT2)
- [LoopQ: Quantization for Looped Language Models](https://arxiv.org/abs/2605.16343) (arXiv, 2026-05)
- [Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](https://arxiv.org/abs/2605.07721) (arXiv, 2026-05)
- [Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](https://arxiv.org/abs/2510.14961) (arXiv, 2025-10) · [Code](https://github.com/seal-rg/recurrent-pretraining)

</details>

<a id="adaptive-computation-halting"></a>

#### Adaptive Computation & Halting

Choosing how many loops each token or request receives.

<details>
<summary>View 31 entries</summary>

- [Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers](https://arxiv.org/abs/2612.32628) (arXiv, 2026-12)
- [Closing the Loop with Fixed-Point Self-Attention](https://arxiv.org/abs/2611.40535) (NeurIPS, 2026)
- [SwiftLoop: Selective Refinement for Adaptive Implicit Reasoning in Looped Transformers](https://arxiv.org/abs/2611.31481) (arXiv, 2026-11)
- [Specialized Large Language Models for Markovian Reasoning: Structural Cache Compression, Transition Pretraining, and Dual-Loop Transformers](https://arxiv.org/abs/2611.28285) (arXiv, 2026-11)
- [Mixture of Latent Recursions for Low-Rank Adaptation](https://arxiv.org/abs/2611.27823) (arXiv, 2026-11)
- [Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models](https://arxiv.org/abs/2611.12293) (arXiv, 2026-11)
- [Library of Layers (LoL): Adaptively Ordering Transformer Layers at Runtime](https://arxiv.org/abs/2611.03526) (arXiv, 2026-11) · [Code](https://github.com/arahmani1/library-of-layers)
- [When Does Adaptive Halting Win? Selection Rules Matter in Looped Language Models](https://arxiv.org/abs/2611.02333) (arXiv, 2026-11) · [Code](https://github.com/lonewolf15116/lookahead-halting)
- [Do Halting Heads Really Save Compute in Looped Language Models?](https://arxiv.org/abs/2610.32246) (arXiv, 2026-10)
- [Spherical Fixed-Point Reasoners: Adaptive Loop Halting on the Hypersphere](https://arxiv.org/abs/2610.25646) (arXiv, 2026-10) · [Code](https://github.com/arberzela/sfprm)
- [LEV: Thinking Fast and Deep with Looped Decision Models](https://arxiv.org/abs/2610.20951) (arXiv, 2026-10) · [Code](https://github.com/OpenLAIR/lev)
- [Adaptive-Depth Is a Finishing Stage](https://arxiv.org/abs/2610.14252) (NeurIPS Workshop, 2026)
- [Enabling Dynamic Computation in Looped LMs](https://arxiv.org/abs/2610.09013) (arXiv, 2026-10)
- [Improving Test-Time Scaling with Adaptive Looped Transformers](https://arxiv.org/abs/2609.35748) (arXiv, 2026-09) · [Code](https://github.com/thu-nics/TaH)
- [T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](https://arxiv.org/abs/2609.15160) (arXiv, 2026-09) · [Code](https://github.com/YuMingQian1234/T-LoopFormer)
- [RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](https://arxiv.org/abs/2609.03379) (arXiv, 2026-09)
- [Where Cognition Lives: Dissecting Emergent from Computed Function in a Minimal Complete Cognitive Architecture](https://arxiv.org/abs/2608.22347) (arXiv, 2026-08) · [Code](https://github.com/fmarrabal/miuracognitive)
- [Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427) (arXiv, 2026-07) · [Code](https://github.com/jlognn/depth-recurrent-convergence)
- [Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts](https://arxiv.org/abs/2607.20519) (arXiv, 2026-07)
- [Reproducing Recurrent Transformers: The CoTFormer](https://arxiv.org/abs/2607.19405) (arXiv, 2026-07)
- [Learning to Refine Hidden States for Reliable LLM Reasoning](https://arxiv.org/abs/2606.17524) (arXiv, 2026-06) · [Code](https://github.com/tongyu0924/Learning-to-Refine-Hidden-States-for-Reliable-LLM-Reasoning)
- [PonderLM-3: Adaptive Token-Wise Pondering with Differentiable Masking](https://arxiv.org/abs/2603.02023) (arXiv, 2026-03)
- [AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth](https://arxiv.org/abs/2603.01914) (arXiv, 2026-03)
- [LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://arxiv.org/abs/2602.11451) (ICLR, 2026) · [Code](https://github.com/armenjeddi/loopformer)
- [Understanding Dynamic Compute Allocation in Recurrent Transformers](https://arxiv.org/abs/2602.08864) (arXiv, 2026-02) · [Code](https://github.com/merlresearch/ANIRA)
- [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577) (ICML, 2026) · [Code](https://github.com/thu-nics/TaH)
- [Two-Scale Latent Dynamics for Recurrent-Depth Transformers](https://arxiv.org/abs/2509.23314) (arXiv, 2025-09)
- [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524) (NeurIPS, 2025) · [Code](https://github.com/raymin0223/mixture_of_recursions)
- [Inner Thinking Transformer: Leveraging Dynamic Depth Scaling to Foster Adaptive Internal Thinking](https://arxiv.org/abs/2502.13842) (arXiv, 2025-02)
- [Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement](https://arxiv.org/abs/2502.12214) (arXiv, 2025-02)
- [Investigating Recurrent Transformers with Dynamic Halt](https://arxiv.org/abs/2402.00976) (arXiv, 2024-02) · [Code](https://github.com/JRC1995/InvestigatingRecurrentTransformers)

</details>

[Back to the catalog](#catalog)

<a id="analysis-applications"></a>

### Analysis & applications

Latent dynamics and applications beyond text.

<a id="interpretability-latent-dynamics"></a>

#### Interpretability & Latent Dynamics

What each loop computes, and how depth affects safety and privacy.

<details>
<summary>View 43 entries</summary>

- [Looping Can Improve LLM Self-Assessment](https://arxiv.org/abs/2612.36998) (arXiv, 2026-12)
- [The Depth Tax: How Looped Language Models Spend Recurrence Across Languages](https://arxiv.org/abs/2612.35043) (arXiv, 2026-12)
- [Reasoning under a cover text: the "last-loop" memory of a looped transformer can make its chain of thought silent about its computation](https://arxiv.org/abs/2612.32448) (arXiv, 2026-12)
- [Depth-Shallow Alignment: Diagnosing Safety Blind Spots in Recurrent-Depth Models](https://arxiv.org/abs/2612.32260) (arXiv, 2026-12)
- [DISA: A Depth-Indexed Safety Audit for Looped Language Models](https://arxiv.org/abs/2612.32176) (arXiv, 2026-12)
- [Depth Is a Privacy Surface: Auditing, Unlearning, and Controlling Privacy in Looped Language Models](https://arxiv.org/abs/2612.30129) (arXiv, 2026-12)
- [On Second Thought: Refusal Recovery in Looped Language Models](https://arxiv.org/abs/2612.26922) (arXiv, 2026-12)
- [Do Loops Count as Reasoning Steps? On the Nature of Recurrence in Pretrained Looped Language Models](https://arxiv.org/abs/2612.25599) (arXiv, 2026-12)
- [The Dynamics of Channel Dominance in Looped Transformers](https://arxiv.org/abs/2612.21667) (arXiv, 2026-12)
- [Looped Transformers Share One Feature Space and Repair Removed Features](https://arxiv.org/abs/2612.21288) (arXiv, 2026-12)
- [ReCoIL: Recognition-Control Inertia in Looped Language Models](https://arxiv.org/abs/2612.20316) (arXiv, 2026-12)
- [Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models](https://arxiv.org/abs/2612.18672) (arXiv, 2026-12)
- [Depth Without Composition: Why Pretrained Looped Language Models Fail Latent Two-Hop Reasoning](https://arxiv.org/abs/2612.17704) (arXiv, 2026-12)
- [Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs](https://arxiv.org/abs/2612.11435) (arXiv, 2026-12)
- [Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs](https://arxiv.org/abs/2612.09976) (arXiv, 2026-12)
- [What Extra Euler Steps Reveal About Residual Networks: Feature Dynamics in Weight-Tied and Untied Stages](https://arxiv.org/abs/2612.06303) (arXiv, 2026-12) · [Code](https://github.com/jaume2000/dynamics_skip_nn)
- [When do stored facts become available in looped transformers?](https://arxiv.org/abs/2611.28808) (arXiv, 2026-11)
- [Latent Fact Composition under Next-Token Training](https://arxiv.org/abs/2611.21921) (arXiv, 2026-11)
- [Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/abs/2610.34639) (arXiv, 2026-10) · [Code](https://github.com/Muuzzziiy/cql-handoff)
- [Copied, Mixed or Computed? Testing Latent Intermediate Values with Minimal Pairs](https://arxiv.org/abs/2610.28498) (arXiv, 2026-10) · [Code](https://github.com/Aur-Shalev-Merin/present-but-hard-to-read)
- [Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://arxiv.org/abs/2610.24135) (NeurIPS, 2026) · [Code](https://github.com/magnus-sesodia/insidetheloop)
- [Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers](https://arxiv.org/abs/2610.19768) (arXiv, 2026-10)
- [Monitoring latent reasoning in looped language models](https://arxiv.org/abs/2610.18127) (arXiv, 2026-10)
- [Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models](https://arxiv.org/abs/2610.15218) (arXiv, 2026-10)
- [On the Chain-of-Thought Monitorability of Looped Language Models](https://arxiv.org/abs/2610.02741) (arXiv, 2026-10)
- [Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](https://arxiv.org/abs/2609.39892) (arXiv, 2026-09) · [Code](https://github.com/wjjpku/howloop)
- [Not All Thinking is Created Equal: Latent Reasoning Discovers a Recurrent Search Algorithm for Depth Generalization](https://arxiv.org/abs/2609.35643) (arXiv, 2026-09)
- [Prediction Dynamics in Depth-Recurrent Language Models](https://arxiv.org/abs/2609.21383) (arXiv, 2026-09)
- [Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models](https://arxiv.org/abs/2609.19934) (arXiv, 2026-09)
- [Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers](https://arxiv.org/abs/2609.16665) (arXiv, 2026-09)
- [Fractal basins trap latent reasoning](https://arxiv.org/abs/2609.04963) (arXiv, 2026-09)
- [Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?](https://arxiv.org/abs/2609.01924) (arXiv, 2026-09)
- [Dynamical phase selection controls compute scaling in looped transformers](https://arxiv.org/abs/2608.26556) (arXiv, 2026-08)
- [Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner](https://arxiv.org/abs/2608.16085) (arXiv, 2026-08) · [Code](https://github.com/primecalibre-research/ltg-replication-receipts)
- [The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner](https://arxiv.org/abs/2608.03263) (arXiv, 2026-08) · [Code](https://github.com/primecalibre-research/ltg-replication-receipts)
- [Operational Proto-Introspection in Looped Language Models: Reading Correctness Before the Answer](https://arxiv.org/abs/2607.18553) (arXiv, 2026-07)
- [Observable Patterns Are Not Explanations: A Causal-Geometric Analysis of Latent Reasoning Models](https://arxiv.org/abs/2606.12689) (arXiv, 2026-06)
- [A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/abs/2604.11791) (NeurIPS, 2026)
- [Reading Human Preference from Looped Transformer Internal States](https://arxiv.org/abs/2604.09870) (arXiv, 2026-04)
- [Step-resolved data attribution for looped transformers](https://arxiv.org/abs/2602.10097) (arXiv, 2026-02) · [Code](https://github.com/gkaissis/step-decomposed-influence-oss)
- [Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?](https://arxiv.org/abs/2601.10242) (arXiv, 2026-01)
- [Latent Thinking Optimization: Your Latent Reasoning Language Model Secretly Encodes Reward Signals in Its Latent Thoughts](https://arxiv.org/abs/2509.26314) (arXiv, 2025-09) · [Code](https://github.com/ninglab/LTO)
- [Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](https://arxiv.org/abs/2507.02199) (Workshop, 2025) · [Code](https://github.com/wenquanlu/huginn-latent-cot)

</details>

<a id="applications-cross-modal"></a>

#### Applications & Cross-Modal

Vision, diffusion, robotics, science, and recommendation.

<details>
<summary>View 125 entries</summary>

- [How Should We Loop a Video Diffusion Transformer?](https://arxiv.org/abs/2612.32796) (arXiv, 2026-12)
- [Short-term multi-region electricity demand forecasting using multitasking weight-tied recursive networks with deep ensembling](https://arxiv.org/abs/2612.29763) (arXiv, 2026-12)
- [OptLoop: Joint Step-and-Loop Allocation for Looped Diffusion Transformers](https://arxiv.org/abs/2612.28420) (arXiv, 2026-12)
- [GenLoop: Adaptive Looped Diffusion Transformer for Video Generation](https://arxiv.org/abs/2612.28061) (arXiv, 2026-12)
- [Loop-PNN: Recurrent Depth for Physics-Based Oscillator Networks](https://arxiv.org/abs/2612.26501) (arXiv, 2026-12) · [Code](https://github.com/xuanxixue/AetherPoem-PNN)
- [Don't Restart the Loop: Carrying State in Looped Diffusion Language Models](https://arxiv.org/abs/2612.24815) (arXiv, 2026-12)
- [Where Does More Computation Help? Investigating Spatial Heterogeneity in Geospatial Forecasting with Looped Transformers](https://arxiv.org/abs/2612.23966) (arXiv, 2026-12)
- [C-Looped-DiTs: Compressed Looped Diffusion Transformers for Efficient Text-to-Image Synthesis](https://arxiv.org/abs/2612.23492) (arXiv, 2026-12)
- [Thinking is Talking: Looped Transformers Natively Support Latent Communication](https://arxiv.org/abs/2612.16395) (arXiv, 2026-12)
- [LoopChem: Addressing Representation Alignment and Derivation-State Decay across Loops in Molecular String Generation](https://arxiv.org/abs/2612.14519) (arXiv, 2026-12)
- [Looped Foundation Transformer for Video Geometry](https://arxiv.org/abs/2612.12494) (arXiv, 2026-12) · [Code](https://github.com/HorizonRobotics/LoFT)
- [RiboLoop: A parameter-efficient and interpretable RNA foundation Model](https://arxiv.org/abs/2612.12434) (arXiv, 2026-12) · [Code](https://github.com/mbzuai-pai/RiboLoop)
- [RecScale: Stack Less, Loop More for Parameter-Efficient Scaling in Sequential Recommendation](https://arxiv.org/abs/2612.12107) (arXiv, 2026-12) · [Code](https://github.com/KevinC2015/RecScale)
- [LoopViM: Looped Visual Memory Transformer](https://arxiv.org/abs/2612.11715) (arXiv, 2026-12) · [Code](https://github.com/Inception3D/LoopViM)
- [Looped Conditioning for Generative Image Restoration](https://arxiv.org/abs/2612.10918) (arXiv, 2026-12)
- [Structure-from-Motion by Looping a Feedforward Transformer](https://arxiv.org/abs/2612.10865) (arXiv, 2026-12) · [Code](https://github.com/facebookresearch/loopmap)
- [TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs](https://arxiv.org/abs/2612.10823) (arXiv, 2026-12) · [Code](https://github.com/GVCLab/TinyLoop)
- [LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation](https://arxiv.org/abs/2612.09152) (arXiv, 2026-12)
- [JELLO: Learning to Loop Diffusion Transformers for Reward Alignment](https://arxiv.org/abs/2612.09015) (arXiv, 2026-12) · [Code](https://github.com/leo-lj-zhu/jello-code)
- [Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers](https://arxiv.org/abs/2612.07682) (arXiv, 2026-12)
- [LoopMOF: Looped Diffusion for All-Atom Generation of Metal-Organic Frameworks](https://arxiv.org/abs/2612.06822) (arXiv, 2026-12)
- [LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers](https://arxiv.org/abs/2612.06316) (arXiv, 2026-12) · [Code](https://github.com/AFARI-Research/LoopDrive)
- [LoopT³: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction](https://arxiv.org/abs/2612.03196) (arXiv, 2026-12)
- [BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision](https://arxiv.org/abs/2612.03102) (arXiv, 2026-12)
- [Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers](https://arxiv.org/abs/2612.02451) (arXiv, 2026-12)
- [LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control](https://arxiv.org/abs/2611.41903) (arXiv, 2026-11)
- [Mixture of Looped Modalities](https://arxiv.org/abs/2611.41582) (arXiv, 2026-11)
- [IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction](https://arxiv.org/abs/2611.41178) (arXiv, 2026-11)
- [What Survives a Loop? A Shared Decision Model for Encoders and Decoders](https://arxiv.org/abs/2611.40948) (arXiv, 2026-11)
- [Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video](https://arxiv.org/abs/2611.40542) (arXiv, 2026-11) · [Code](https://github.com/jbistanbul/vloop)
- [VeloLoop: Mixture-of-Loops Observation Encoders for Flow-Matching Manipulation Policies](https://arxiv.org/abs/2611.39287) (arXiv, 2026-11)
- [Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling](https://arxiv.org/abs/2611.36219) (arXiv, 2026-11) · [Code](https://github.com/Looped-WAM/Looped-WAM)
- [Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers](https://arxiv.org/abs/2611.34199) (arXiv, 2026-11)
- [Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction](https://arxiv.org/abs/2611.33948) (arXiv, 2026-11)
- [Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models](https://arxiv.org/abs/2611.33722) (arXiv, 2026-11)
- [LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement](https://arxiv.org/abs/2611.32175) (arXiv, 2026-11)
- [LoopDVR: Looped Transformer for Efficient Dense Visual Recognition](https://arxiv.org/abs/2611.32067) (arXiv, 2026-11) · [Code](https://github.com/Intellindust-AI-Lab/LoopDVR)
- [Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](https://arxiv.org/abs/2611.31977) (arXiv, 2026-11) · [Code](https://github.com/WinterCCC/Distill-to-Loop)
- [DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](https://arxiv.org/abs/2611.30844) (arXiv, 2026-11) · [Code](https://github.com/OneBoxCream/DyLoMo-DiT)
- [MoR4Rec: Mixture-of-Recursion for Sequential Recommendation](https://arxiv.org/abs/2611.29462) (arXiv, 2026-11)
- [loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning](https://arxiv.org/abs/2611.29180) (arXiv, 2026-11)
- [LoopSight: Looped Vision Transformers with Gated Prediction Memory](https://arxiv.org/abs/2611.28575) (arXiv, 2026-11) · [Code](https://github.com/feufhd/LoopSight)
- [Depth-Linked Residual Tokens for Multimodal Retrieval and Generation](https://arxiv.org/abs/2611.26752) (arXiv, 2026-11)
- [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/abs/2611.26275) (arXiv, 2026-11)
- [LoopedWAM: Looped World Action Models for Elastic Inference](https://arxiv.org/abs/2611.25595) (arXiv, 2026-11) · [Code](https://github.com/anhdao69/LoopedWAM)
- [LoopPrune: Recurrent Pruning for Looped Diffusion Transformers](https://arxiv.org/abs/2611.22757) (arXiv, 2026-11)
- [LoopZip: Visual Token Compression for Efficient Looped Vision-Language Models](https://arxiv.org/abs/2611.22728) (arXiv, 2026-11)
- [When Does Reusing Layers Help Multimodal Embeddings?](https://arxiv.org/abs/2611.19827) (arXiv, 2026-11)
- [One Block Is Enough: LoopMR for Accelerated MRI Reconstruction](https://arxiv.org/abs/2611.14947) (arXiv, 2026-11) · [Code](https://github.com/hym97/LoopMR)
- [WiFo-R: Wireless Foundation Model with Recurrent Channel Representation](https://arxiv.org/abs/2611.11275) (arXiv, 2026-11)
- [Solv3R: 3D Looped Transformer as a Multi-view Solver](https://arxiv.org/abs/2611.02857) (arXiv, 2026-11) · [Code](https://ubc-vision.github.io/solv3r/)
- [ElTab: Elastically Looped Tabular Transformers](https://arxiv.org/abs/2610.41819) (arXiv, 2026-10)
- [Depth through Recurrence: Towards Ultra-Efficient On-Device ASR](https://arxiv.org/abs/2610.37833) (arXiv, 2026-10)
- [Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks](https://arxiv.org/abs/2610.34563) (arXiv, 2026-10)
- [LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](https://arxiv.org/abs/2610.34157) (arXiv, 2026-10)
- [Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models](https://arxiv.org/abs/2610.30824) (arXiv, 2026-10)
- [Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation](https://arxiv.org/abs/2610.30128) (arXiv, 2026-10) · [Code](https://github.com/Elpmis117/LoopRec)
- [Looped Uniform Diffusion Language Models](https://arxiv.org/abs/2610.30066) (arXiv, 2026-10) · [Code](https://github.com/SaitejaUtpala/looped_udlm)
- [HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction](https://arxiv.org/abs/2610.28339) (arXiv, 2026-10)
- [Exploring Recurrent-Depth Language Models for Multitask Clinical Text Processing](https://arxiv.org/abs/2610.27559) (arXiv, 2026-10)
- [recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models](https://arxiv.org/abs/2610.26747) (arXiv, 2026-10) · [Code](https://github.com/chandar-lab/AMPLIFY/tree/recamplify)
- [LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers](https://arxiv.org/abs/2610.17877) (arXiv, 2026-10)
- [Chain Dimension Scaling: Communication-Efficient Loop-Style Scaling for Industrial Short-Video Ranking](https://arxiv.org/abs/2610.16415) (arXiv, 2026-10)
- [Recurrent In-Context Learning for Tabular Foundation Models](https://arxiv.org/abs/2610.14998) (arXiv, 2026-10)
- [Scaling RNA Foundation Models through Iterative Refinement](https://arxiv.org/abs/2610.13106) (arXiv, 2026-10)
- [One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts](https://arxiv.org/abs/2610.12448) (arXiv, 2026-10)
- [SanSi: A Looped Typed Decision Model for System 1.5 Thinking](https://arxiv.org/abs/2610.07730) (arXiv, 2026-10) · [Code](https://minnesotanlp.github.io/Sansi/)
- [TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity](https://arxiv.org/abs/2610.07559) (arXiv, 2026-10)
- [LiFT: Loop Flow Transformers](https://arxiv.org/abs/2610.05538) (arXiv, 2026-10)
- [LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration](https://arxiv.org/abs/2610.05109) (arXiv, 2026-10)
- [AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models](https://arxiv.org/abs/2610.06949) (arXiv, 2026-10)
- [ALoDLM: Adaptively Looped Diffusion Language Models](https://arxiv.org/abs/2610.04198) (arXiv, 2026-10) · [Code](https://github.com/amazon-science/ALoDLM)
- [LAST: Looped Audio Spectrogram Transformer](https://arxiv.org/abs/2610.01926) (arXiv, 2026-10)
- [DeepJEPA: Scaling World Models from Within](https://arxiv.org/abs/2610.00368) (arXiv, 2026-09)
- [Looped Diffusion Transformer](https://arxiv.org/abs/2609.40305) (arXiv, 2026-09) · [Code](https://github.com/OpenSenseNova/Looped-DiT)
- [LoopVL: Recurrent Visual Intelligence](https://arxiv.org/abs/2609.38426) (arXiv, 2026-09) · [Code](https://github.com/Tier-Flow/LoopVL)
- [Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction](https://arxiv.org/abs/2609.37905) (arXiv, 2026-09)
- [Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue](https://arxiv.org/abs/2609.37818) (arXiv, 2026-09)
- [Procedural Core: A Compact Recurrent Initialization for Vision Transformers](https://arxiv.org/abs/2609.37631) (arXiv, 2026-09)
- [Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning](https://arxiv.org/abs/2609.37432) (arXiv, 2026-09) · [Code](https://github.com/camail-official/LoopedActor)
- [LoopICL: Looping a single transformer block to solve tabular tasks](https://arxiv.org/abs/2609.36108) (arXiv, 2026-09)
- [FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL](https://arxiv.org/abs/2609.34488) (arXiv, 2026-09)
- [MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models](https://arxiv.org/abs/2610.08830) (arXiv, 2026-09)
- [LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking](https://arxiv.org/abs/2609.33306) (arXiv, 2026-09)
- [Depth through recurrence: Looped transformers for flow-matching TTS](https://arxiv.org/abs/2609.29768) (arXiv, 2026-09)
- [Adaptive Depth and Expert Refinement for Efficient Speech Enhancement](https://arxiv.org/abs/2609.22824) (arXiv, 2026-09) · [Code](https://github.com/Luxikun669/ADER)
- [CoReLoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection](https://arxiv.org/abs/2609.19818) (arXiv, 2026-09)
- [Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG](https://arxiv.org/abs/2609.15498) (arXiv, 2026-09)
- [FlowTSFM: Turning Encoder Depth into Quantile Transport](https://arxiv.org/abs/2609.13640) (arXiv, 2026-09)
- [LoopVAE: Recurrent Depth Across Scales for Visual Tokenization](https://arxiv.org/abs/2609.11516) (arXiv, 2026-09)
- [Looped Language Models Improve Compositional Tool Calling](https://arxiv.org/abs/2608.18171) (arXiv, 2026-08)
- [bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning](https://arxiv.org/abs/2608.06727) (arXiv, 2026-08)
- [Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision](https://arxiv.org/abs/2608.04879) (arXiv, 2026-08)
- [Loop-Mamba: A Loop Mamba with Degradation-Aware and Shared Memory for Old Photo Restoration](https://arxiv.org/abs/2608.02346) (arXiv, 2026-08)
- [REIMU: Efficient Heterogeneous Hierarchical Reasoning for SSL-Based Speech Deepfake Detection](https://arxiv.org/abs/2608.00857) (arXiv, 2026-08) · [Code](https://github.com/saki-ciallo/REIMU-SDD)
- [ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding](https://arxiv.org/abs/2607.28751) (arXiv, 2026-07)
- [Recursive transformers for semiconductor thermo-mechanical reliability](https://arxiv.org/abs/2607.27251) (arXiv, 2026-07)
- [LatentMT: Machine Translation with Latent Reasoning](https://arxiv.org/abs/2607.18618) (arXiv, 2026-07) · [Code](https://github.com/UBC-NLP/LatentMT)
- [RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation](https://arxiv.org/abs/2607.12945) (RecSys, 2026)
- [RecRec: Recursive Refinement for Sequential Recommendation](https://arxiv.org/abs/2607.10541) (arXiv, 2026-07)
- [Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers](https://arxiv.org/abs/2607.00774) (WACV, 2026)
- [Looped World Models](https://arxiv.org/abs/2606.18208) (arXiv, 2026-06)
- [Recursive Scaling in Masked Diffusion Models](https://arxiv.org/abs/2606.18022) (arXiv, 2026-06)
- [Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition](https://arxiv.org/abs/2606.09357) (arXiv, 2026-06)
- [Forward-Free Diffusion Language Models with BPTT-Free Looped Refinement](https://arxiv.org/abs/2606.08357) (arXiv, 2026-06)
- [Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers](https://arxiv.org/abs/2606.04678) (arXiv, 2026-06) · [Code](https://github.com/idiap/LARM)
- [BA-T: An Iterative Transformer for Two-View Bundle Adjustment](https://arxiv.org/abs/2606.03287) (NeurIPS, 2026) · [Code](https://github.com/zhangganlin/BA-T)
- [Fixed-Point Masked Generative Modeling](https://arxiv.org/abs/2605.31215) (arXiv, 2026-05) · [Code](https://github.com/andreamiele/fp-mgm)
- [Déjà View: Looping Transformers for Multi-View 3D Reconstruction](https://arxiv.org/abs/2605.30215) (NeurIPS, 2026) · [Code](https://github.com/nv-tlabs/dvlt)
- [Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication](https://arxiv.org/abs/2606.00114) (arXiv, 2026-05)
- [One Pass Is Not Enough: Recursive Latent Refinement for Generative Models](https://arxiv.org/abs/2605.15309) (arXiv, 2026-05)
- [Investigating Single-Block Recurrence in Vision Transformers for Image Recognition](https://arxiv.org/abs/2605.10661) (arXiv, 2026-05)
- [LoopVLA: Learning Sufficiency in Recurrent Refinement for Vision-Language-Action Models](https://arxiv.org/abs/2605.09948) (arXiv, 2026-05)
- [RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction](https://arxiv.org/abs/2605.03999) (arXiv, 2026-05)
- [Visual Implicit Autoregressive Modeling](https://arxiv.org/abs/2605.01220) (ICML, 2026) · [Code](https://github.com/mobiushy/VIAR)
- [ReMoA: Recursive Modular Adaptation via Sparse Latent Refinement in Multimodal Diffusion Models](https://arxiv.org/abs/2604.25299) (arXiv, 2026-04)
- [LoopCTR: Unlocking the Loop Scaling Power for Click-Through Rate Prediction](https://arxiv.org/abs/2604.19550) (arXiv, 2026-04)
- [ELT: Elastic Looped Transformers for Visual Generation](https://arxiv.org/abs/2604.09168) (ECCV, 2026)
- [LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition](https://arxiv.org/abs/2603.29057) (arXiv, 2026-03)
- [Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models](https://arxiv.org/abs/2602.09080) (arXiv, 2026-02)
- [Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning](https://arxiv.org/abs/2602.07845) (arXiv, 2026-02) · [Code](https://rd-vla.github.io/)
- [LoopViT: Scaling Visual ARC with Looped Transformers](https://arxiv.org/abs/2602.02156) (arXiv, 2026-02) · [Code](https://github.com/WenjieShu/LoopViT)
- [Block-Recurrent Dynamics in Vision Transformers](https://arxiv.org/abs/2512.19941) (arXiv, 2025-12)
- [LARES: Latent Reasoning for Sequential Recommendation](https://arxiv.org/abs/2505.16865) (arXiv, 2025-05)
- [Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](https://arxiv.org/abs/2502.15794) (ICML, 2025) · [Code](https://github.com/khalil-research/ConsFormer)

</details>

[Back to the catalog](#catalog)

<a id="surveys-related-reasoning"></a>

### Surveys & related reasoning

Overviews and adjacent approaches to latent reasoning.

<a id="surveys"></a>

#### Surveys

Overviews of looped transformers and latent reasoning.

<details>
<summary>View 7 entries</summary>

- [A Survey of Looped Transformers](https://doi.org/10.6084/m9.figshare.35397742) (Figshare, 2026-12) · [Code](https://github.com/Hoyant-Su/Looped-Transformers)
- [Looped Transformers: From Parameter Efficiency to Inference-Time Scaling](https://arxiv.org/abs/2612.21644) (arXiv, 2026-12)
- [Looped Transformers: Architecture, Training, and Inference](https://arxiv.org/abs/2611.35712) (arXiv, 2026-11)
- [Looped Language Models: A Survey and Meta-Analysis of Recurrent-Depth Transformers](https://doi.org/10.20944/preprints202610.1404.v1) (Preprints.org, 2026-10)
- [Implicit Reasoning in Large Language Models: A Comprehensive Survey](https://arxiv.org/abs/2509.02350) (arXiv, 2025-09) · [Code](https://github.com/digailab/awesome-llm-implicit-reasoning)
- [A Survey on Latent Reasoning](https://arxiv.org/abs/2507.06203) (arXiv, 2025-07) · [Code](https://github.com/multimodal-art-projection/LatentCoT-Horizon/)
- [Reasoning Beyond Language: A Comprehensive Survey on Latent Chain-of-Thought Reasoning](https://arxiv.org/abs/2505.16782) (EMNLP Findings, 2026) · [Code](https://github.com/EIT-NLP/Awesome-Latent-CoT)

</details>

<a id="related-latent-reasoning-beyond-looping"></a>

#### Related: Latent Reasoning Beyond Looping

Adjacent latent-reasoning work that compares with or builds on looping.

<details>
<summary>View 30 entries</summary>

- [SeDo: Learning to Reason Implicitly Improves Explicit Reasoning on Harder Problems](https://arxiv.org/abs/2612.01625) (arXiv, 2026-12)
- [Attention Latent Feedback](https://arxiv.org/abs/2611.31154) (arXiv, 2026-11) · [Code](https://github.com/xjxyys/ALF)
- [Latent Lattice Language Models](https://arxiv.org/abs/2611.21608) (arXiv, 2026-11)
- [Latent Feedback Is a Compute and Data Amplifier](https://arxiv.org/abs/2611.20404) (arXiv, 2026-11) · [Code](https://github.com/ifm-ai/LoRM)
- [Learning When to Think Aloud in Latent Reasoning](https://arxiv.org/abs/2611.06108) (arXiv, 2026-11)
- [Does Latent Chain-of-Thought Actually Reason? A Single, Unifying Taxonomy for Latent Reasoning](https://arxiv.org/abs/2610.21182) (arXiv, 2026-10)
- [INTACT: Inducing Latent Reasoning on a Frozen Backbone](https://arxiv.org/abs/2610.19568) (arXiv, 2026-10)
- [Dynamic K-Head: Difficulty-Supervised Budget Selection for Continuous Latent Reasoning](https://arxiv.org/abs/2610.17679) (arXiv, 2026-10)
- [Assessing Adversarial Robustness of Latent Reasoning Models](https://arxiv.org/abs/2609.22228) (arXiv, 2026-09) · [Code](https://github.com/PKU-ML/latent-reasoning-model-assessment)
- [Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs](https://arxiv.org/abs/2609.01117) (arXiv, 2026-09)
- [Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](https://arxiv.org/abs/2607.25915) (arXiv, 2026-07)
- [J-CoT: Chain-of-Thought in J-Space](https://arxiv.org/abs/2607.21981) (arXiv, 2026-07)
- [SLPO: Scaling Latent Reasoning via a Surrogate Policy](https://arxiv.org/abs/2607.19691) (arXiv, 2026-07) · [Code](https://github.com/ModalityDance/SLPO)
- [T²MLR: Transformer with Temporal Middle-Layer Recurrence](https://arxiv.org/abs/2607.15178) (arXiv, 2026-07) · [Code](https://github.com/princeton-pli/T2MLR)
- [Why Limit the Residual Stream to Layers and Not Tokens? Persistent Memory for Continuous Latent Reasoning](https://arxiv.org/abs/2606.07720) (arXiv, 2026-06)
- [MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action](https://arxiv.org/abs/2606.06245) (arXiv, 2026-06)
- [Latent Chain-of-Thought Improves Structured-Data Transformers](https://arxiv.org/abs/2605.11262) (arXiv, 2026-05)
- [State Stream Transformer (SST) V2: Parallel Training of Nonlinear Recurrence for Latent Space Reasoning](https://arxiv.org/abs/2605.00206) (arXiv, 2026-04)
- [Recursive Multi-Agent Systems](https://arxiv.org/abs/2604.25917) (arXiv, 2026-04)
- [The Topological Trouble With Transformers](https://arxiv.org/abs/2604.17121) (arXiv, 2026-04)
- [Closed-Loop Transformers: Autoregressive Modeling as Iterative Latent Equilibrium](https://arxiv.org/abs/2511.21882) (arXiv, 2025-11)
- [Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts](https://arxiv.org/abs/2510.07358) (arXiv, 2025-10)
- [Coevolutionary Continuous Discrete Diffusion: Make Your Diffusion Language Model a Latent Reasoner](https://arxiv.org/abs/2510.03206) (ICML, 2026)
- [A Formal Comparison Between Chain of Thought and Latent Thought](https://arxiv.org/abs/2509.25239) (ICML, 2026)
- [AbbIE: Autoregressive Block-Based Iterative Encoder for Efficient Sequence Modeling](https://arxiv.org/abs/2507.08567) (arXiv, 2025-07)
- [PonderLM: Pretraining Language Models to Ponder in Continuous Space](https://arxiv.org/abs/2505.20674) (ICLR, 2026) · [Code](https://github.com/LUMIA-Group/PonderingLM)
- [Compressed Chain of Thought: Efficient Reasoning Through Dense Representations](https://arxiv.org/abs/2412.13171) (arXiv, 2024-12)
- [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) (COLM, 2025) · [Code](https://github.com/facebookresearch/coconut)
- [Mixture-of-Depths: Dynamically allocating compute in transformer-based language models](https://arxiv.org/abs/2404.02258) (arXiv, 2024-04)
- [Think before you speak: Training Language Models With Pause Tokens](https://arxiv.org/abs/2310.02226) (ICLR, 2024)

</details>

[Back to the catalog](#catalog)

## Scope

The collection covers models that repeat layers with shared weights, compact recursive reasoners, and methods for training, serving, or analyzing them. Work on latent chain-of-thought is included only when it compares with or builds on looping. Inclusion is not an endorsement: most entries are preprints, and reported results have not been reproduced here.

Related lists with a different focus: [Awesome Loop Models](https://github.com/huskydoge/Awesome-Loop-Models) · [Looped Transformers survey list](https://github.com/Hoyant-Su/Looped-Transformers) · [Awesome Tiny Recursive Models](https://github.com/kuoyang1999/awesome-tiny-recursive-models) · [Awesome Latent CoT](https://github.com/EIT-NLP/Awesome-Latent-CoT). Their public reference lists were used to check coverage for the 2026-12-22 update.

## Contributing

Corrections and missing papers are welcome. [Suggest a paper](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) or follow the [contribution guide](CONTRIBUTING.md) to open a pull request. This README is generated from [data/papers.csv](data/papers.csv) and [data/site.json](data/site.json); please do not edit it by hand.

## Citation

```bibtex
@misc{awesome_loop_transformer_2026,
  title = {Awesome Loop Transformer},
  author = {{Repository contributors}},
  year = {2026},
  url = {https://github.com/asimfish/awesome_loop_transformer}
}
```

## License

Repository text and data are available under [CC BY 4.0](LICENSE), and code under the MIT License. Papers and third-party software retain their own licenses.

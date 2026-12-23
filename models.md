# Open Models and Tools

[Back to the collection](README.md) · [Browse research](https://asimfish.github.io/awesome_loop_transformer/#library)

Released models that repeat layers with shared weights. Loop counts come from the linked model cards, configuration files, or papers, last checked on December 22, 2026. Licenses are the ones declared on each model page on December 23, 2026; read the page before you use a model.

## Language models

| Model | Size | Loops | Training tokens | License | Links |
| --- | --- | --- | --- | --- | --- |
| Inkling 2 Mini | 26.4B MoE, 3.4B active | middle 12 of 24 layers run 3 times | not stated | Apache-2.0 | [Model](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| TML-d24-varloop-research | 26.4B MoE, 3.4B active at one pass | chosen at inference | not stated | Apache-2.0 | [Model](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) |
| Loopie-20B-A2B / 6B-A0.6B | MoE | 2, applied layer by layer | 3.5T | MIT | [20B](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [6B](https://huggingface.co/zitian-gao/Loopie-6B-A0.6B-preview) · [Paper](https://arxiv.org/abs/2607.16051) |
| Metis-1.6 Praxis / Logos | 2.94B-A0.46B / 10.23B-A1.18B hybrid Mamba-2 and attention MoE | 2, whole stack | 1.02T | Apache-2.0 | [Models](https://huggingface.co/Lernex) · [Paper](https://arxiv.org/abs/2610.37903) |
| LoopCoder-V2 | 7B | 2, parallel looping | 18T | Apache-2.0 | [Model](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) · [Paper](https://arxiv.org/abs/2606.18023) |
| Dory2.0-4B | 4B hybrid | 1 to 4, chosen at inference; can cache only the last loop | see model page | OpenMDW-1.1 | [Model](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) · [Paper](https://arxiv.org/abs/2610.12582) |
| Dory1.0-4B | 4B | variable; caches only the last loop | 6T | OpenMDW-1.1 | [Model](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) · [Paper](https://arxiv.org/abs/2611.03998) |
| Huginn-0125 | 3.5B | variable; mean of 32 in training | 0.8T | Apache-2.0 | [Model](https://huggingface.co/tomg-group-umd/huginn-0125) · [Code](https://github.com/seal-rg/recurrent-pretraining) · [Paper](https://arxiv.org/abs/2502.05171) |
| Nanbeige4.3-3B | 3B non-embedding | 2 | see paper | Apache-2.0 | [Model](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) · [Paper](https://arxiv.org/abs/2612.22025) |
| Nanbeige4.2-3B | 3B | 2 | 28T | Apache-2.0 | [Model](https://huggingface.co/Nanbeige/Nanbeige4.2-3B) · [Paper](https://arxiv.org/abs/2607.22083) |
| Ouro 1.4B / 2.6B | 1.4B / 2.6B, base and Thinking variants | 4 by default | 7.7T | Apache-2.0 (2.6B) | [Model](https://huggingface.co/ByteDance/Ouro-2.6B) · [Project](https://ouro-llm.github.io) |
| Accordion-v1.1 | 6B-A0.5B MoE | up to 12 of 24 layers run twice, in five budgets chosen at inference | 5T | CC-BY-NC-4.0 (RL model) | [Model](https://huggingface.co/btzyd/Accordion-v1.1-RL) · [Code](https://github.com/btzyd/Accordion-Loop) · [Paper](https://arxiv.org/abs/2610.32492) |
| OrbitLM-1.8B-Thinking | 1.86B | up to 4, with an exit gate | 1.5T | Apache-2.0 | [Model](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking) · [Code](https://github.com/ai-forever/OrbitLM) · [Paper](https://arxiv.org/abs/2610.00673) |
| Mimir v1.5 / v1.8 | 1.79B HRM-Text | interleaved: 2 high-level and 3 low-level cycles | see model cards | Apache-2.0 (v1.8) | [v1.5](https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5) · [v1.8](https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8) · [Paper](https://arxiv.org/abs/2608.13517) |
| Recurloop | 113M to 1.3B | 2, plus state passed between tokens | 130B (1.3B model) | not stated for weights or code | [Model](https://huggingface.co/zgcagi/Recurloop-1.3B) · [Code](https://github.com/zgcagi/Recurloop) · [Paper](https://arxiv.org/abs/2612.03907) |
| Parcae | 140M to 1.3B | variable; mean of 8 in training (1.3B model) | see paper | MIT (code); not stated for weights | [Model](https://huggingface.co/SandyResearch/parcae-1.3b) · [Code](https://github.com/SandyResearch/parcae) · [Paper](https://arxiv.org/abs/2604.12946) |
| ARLoop | 0.6B / 1.2B | 3, with attention residuals | 0.5T (1.2B model) | Apache-2.0 (1.2B) | [Model](https://huggingface.co/osunlp/ARLoop-1.2B) · [Paper](https://arxiv.org/abs/2611.05234) |
| HRM-Text-1B | 1B | interleaved: 2 high-level and 3 low-level cycles | 40B unique | Apache-2.0 | [Model](https://huggingface.co/sapientinc/HRM-Text-1B) · [Code](https://github.com/sapientinc/HRM-Text) · [Paper](https://arxiv.org/abs/2605.20613) |

## Vision and multimodal models

| Model | Task | Links |
| --- | --- | --- |
| LoopMap | 3D reconstruction by looping a feedforward model | [Code and weights](https://github.com/facebookresearch/loopmap) · [Paper](https://arxiv.org/abs/2612.10865) |
| Déjà View | multi-view 3D reconstruction | [Code](https://github.com/nv-tlabs/dvlt) · [Paper](https://arxiv.org/abs/2605.30215) |
| LoopVL | vision-language modeling with recurrent visual computation | [Model](https://huggingface.co/TierFlow/LoopVL) · [Code](https://github.com/Tier-Flow/LoopVL) |

## Training and serving

| Tool | Use |
| --- | --- |
| [vLLM-RLT](https://github.com/InferMatrixLab/vllm-rlt) | vLLM-based inference engine with loop-level scheduling |
| [LoopTitan](https://github.com/datamllab/LoopTitan) | open research infrastructure for looped mixture-of-experts models |
| [recurrent-pretraining](https://github.com/seal-rg/recurrent-pretraining) | training and inference code for Huginn |
| [OrbitLM](https://github.com/ai-forever/OrbitLM) | pretraining, fine-tuning, reinforcement learning, and inference pipeline |

Something missing or out of date? [Open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) with a link to the model card or paper.

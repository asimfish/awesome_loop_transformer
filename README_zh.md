<!-- Generated from data/readme_zh.md. Do not edit README_zh.md by hand. -->

<p align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg"><img src="assets/logo.svg" alt="Awesome Loop Transformer" width="540"></picture></a>
</p>

<p align="center">关于循环 Transformer 的论文、开源模型和中文导读。</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="catalog.md"><img src="https://img.shields.io/badge/papers-647-17675d" alt="647 篇论文"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/updated-2026--12--23-17675d" alt="更新于 2026-12-23"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC_BY_4.0-596d75" alt="许可：CC BY 4.0"></a>
</p>

<p align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><b>搜索论文</b></a> · <a href="survey/zh/survey_zh.md">综述</a> · <a href="reports/zh/">逐篇解读</a> · <a href="https://asimfish.github.io/awesome_loop_transformer/slides/html/">在线幻灯</a> · <a href="README.md">English</a>
</p>

**循环 Transformer（looped transformer）** 对同一批 token 重复运行同一组层：不增加参数就能增加深度和计算量，有些模型还能在推理时选择循环次数。相关名称还有 recurrent depth、universal transformer 和 recursive reasoning。

## 内容

- **[论文浏览器](https://asimfish.github.io/awesome_loop_transformer/)**：按标题、作者或主题搜索 647 篇论文并查看摘要，也可以看[完整列表](catalog.md)（英文）。
- **[综述](survey/zh/survey_zh.md)**：分类、发展脉络、十条洞察、未解问题，以及 2026 年 11 月和 12 月的更新（[PDF](survey/zh/survey_zh.pdf)）。
- **[逐篇解读](reports/zh/)**：五篇核心论文，每篇开头有速览和示意图，结尾有术语小词典（[合订 PDF](reports/pdf/awesome_loop_transformer_report_zh.pdf)）。
- **[循环真的更好吗](evidence.md)**：循环模型与标准 Transformer 的对比，逐条注明匹配条件（英文）。
- **[开源模型与工具](models.md)**：循环次数、训练量和许可证（英文）。
- **幻灯片**：[在线版](https://asimfish.github.io/awesome_loop_transformer/slides/html/)、[可编辑 PPTX](slides/pptx/awesome_loop_transformer_slides_zh.pptx)、[英文 Beamer](slides/beamer/loop_transformer_slides.pdf)。
- **数据**：[CSV](data/papers.csv)、[JSON](data/library.json)、[BibTeX](data/papers.bib)、[Atom 订阅](https://asimfish.github.io/awesome_loop_transformer/feed.xml)。

时间有限时，5 分钟读下面的十条洞察，30 分钟读综述第 2–4 节和第 6 节，2 小时读五篇逐篇解读。

## 近期发现

截至 2026 年 12 月，数字均由论文作者报告。

- **循环已进入主流模型。** [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) 把 24 层中的中间 12 层运行 3 次。
- **同等算力下可以胜出，但并非总是如此。** 69B 和 51B 的[循环 MoE](https://arxiv.org/abs/2611.34276) 胜过同预算基线；而一项[近 600 次训练的缩放研究](https://arxiv.org/abs/2610.26030)略微支持不循环。
- **推理速度正在改善。** [LoopMax](https://arxiv.org/abs/2612.11533) 用浅层循环起草 token，报告相对自回归解码平均加速 9.9 倍。
- **一次循环不等于一步推理。** 在开源模型中，后面的循环只[改变 3%–22%](https://arxiv.org/abs/2612.25599) 的生成 token。
- **安全性随循环次数变化。** 只在最大深度上做对齐时，[一次循环](https://arxiv.org/abs/2612.32260)可能最缺乏保护。

详见综述[第 10、11 节](survey/zh/survey_zh.md)。

## 先读这五篇

| 论文 | 一句话 | 解读 |
|---|---|---|
| Universal Transformers（2018） | 把 N 层换成同一层重复 T 次，加 ACT 自适应停机；bAbI 联合训练错误率 22.1 → 0.29 | [zh](reports/zh/01_universal_transformers.md) · [中译](papers/zh/1807.03819.zh.pdf) |
| Recurrent Depth / Huginn-3.5B（2025-02） | 800B token 训成 3.5B 循环模型，r 从 4 到 32 时 ARC-E 49.1 → 69.9；定名 recurrent depth | [zh](reports/zh/02_recurrent_depth_huginn.md) · [中译](papers/zh/2502.05171.zh.pdf) |
| Training-Free Looped Transformers（2026-05） | 一层 = ODE 的一步欧拉，正确的循环是细分步长；不训练即让 Qwen3-4B MMLU-Pro +2.64 | [zh](reports/zh/03_training_free_looped.md) · [中译](papers/zh/2605.23872.zh.pdf) |
| LoopCoder-v2（2026-06） | 并行循环 Transformer 中第二次循环几乎是全部：SWE-bench Verified 43.0 → 64.4 → 27.6 | [zh](reports/zh/04_loopcoder_v2.md) · [中译](papers/zh/2606.18023.zh.pdf) |
| Loop the Loopies!（2026-07） | layer-loop + 实测步时匹配 + 两次循环，循环 MoE 第一次在算力匹配下反超 Qwen3-30B-A3B | [zh](reports/zh/05_loop_the_loopies.md) · [中译](papers/zh/2607.16051.zh.pdf) |

## 十条趋势洞察（简版，截至 2026-09-06）

1. **循环深度已跨过"算力匹配"这道门，但门很窄。** Loopie（实测步时匹配）与 SMELT（FLOPs / 参数 / KV 三重匹配）第一次战胜普通 MoE；胜利需要 MoE + 逐层或中段循环 + 两次循环，而且来自把省下的激活内存换成宽度，不是用循环替代参数（一次循环只值 r^0.46 份独立参数）。
2. **"循环几次"分裂成两个 regime。** 预训练算力受限 → 2（Loopie、LoopCoder-v2、SMELT、Nanbeige4.2）；推理算力可变 → 自适应且更深（Huginn 到 32–64）。LoopCoder-v2 的"三次以上回退"是 PLT 位置偏移的代价，不是循环的普适规律。
3. **循环粒度在变细、位置向中段收敛**（相对深度约 0.5）；MoE 必须 layer-mode。
4. **两种哲学**：把已训练模型的中段当 ODE 流（细分步长、保持终点）vs. 从头把循环训成不动点（STARS、Fixed-Point Reasoners、Attractor Models）。
5. **训练稳定性从经验教训变成定理**（残差缩放 1/N、DeepLoop 指数 1/2、学习率可跨循环数迁移）。
6. **推理成本被拆成延迟、KV 内存、量化三个子问题**，各有 2025–2026 年的方案（PLT、扩散式采样器、MELT、Looped Latent Attention 32×、LoopQ）。训练算力匹配 ≠ 推理成本匹配。
7. **隐式循环与显式 CoT 互补而非替代**：LoopCoder-v2 超加、LOTUS 弥合差距；标准 GRPO 与循环模型错配（RLTT、LoopRPT）。
8. **循环擅长"操作"知识，不擅长"存储"知识**——搭配检索、长上下文或 MoE 专家库。
9. **应用从数学谜题扩展到 agent 与具身智能**（SWE-bench、工具调用、VLA）。
10. **生产化已开始，工具链还没跟上。**

完整论证与出处见 [`survey/zh/survey_zh.md`](survey/zh/survey_zh.md)；被二次传播放大的五处说法与原文对照见综述附录 A。

## 参与

漏收论文或发现错误，欢迎[提 issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) 或 PR，流程见 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）。

最初的五篇论文来自微信文章[《刚刚，GPT-6 Astra 背后的 Loop 技术全被挖出来了》](https://mp.weixin.qq.com/s/7vEMyFVpf2O9WL4Lu4gSFQ)（PaperAgent，整理自 [@nrehiew_](https://x.com/nrehiew_/status/2095115984873062675) 的推文串）。

## 许可

文字、报告、幻灯与数据：CC BY 4.0；代码：MIT。原论文版权归作者；`papers/zh/` 的中译为学习用途的衍生作品。

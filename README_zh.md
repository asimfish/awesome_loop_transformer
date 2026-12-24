<!-- Generated from data/readme_zh.md. Do not edit README_zh.md by hand. -->

<p align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg"><img src="assets/logo.svg" alt="Awesome Loop Transformer" width="540"></picture></a>
</p>

<p align="center">关于循环 Transformer 的论文、开源模型和中文导读。</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="catalog.md"><img src="https://img.shields.io/badge/papers-658-17675d" alt="658 篇论文"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/updated-2026--12--24-17675d" alt="更新于 2026-12-24"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC_BY_4.0-596d75" alt="许可：CC BY 4.0"></a>
</p>

<p align="center">
  <a href="https://asimfish.github.io/awesome_loop_transformer/"><b>搜索论文</b></a> · <a href="survey/zh/survey_zh.md">综述</a> · <a href="reports/zh/">逐篇解读</a> · <a href="https://asimfish.github.io/awesome_loop_transformer/slides/html/">在线幻灯</a> · <a href="README.md">English</a>
</p>

**循环 Transformer（looped transformer）** 对同一批 token 重复运行同一组层：不增加参数就能增加深度和计算量，有些模型还能在推理时选择循环次数。相关名称还有 recurrent depth、universal transformer 和 recursive reasoning。

## 内容

- **[论文浏览器](https://asimfish.github.io/awesome_loop_transformer/)**：按标题、作者或主题搜索 658 篇论文并查看摘要，也可以看[完整列表](catalog.md)（英文）。
- **[综述](survey/zh/survey_zh.md)**：发展脉络、十条结论、常见误读和未解问题（[PDF](survey/zh/survey_zh.pdf)）。
- **[入门介绍](guide.md)**：十分钟讲清原理，附一个可以自己运行的小例子（英文）。
- **[逐篇解读](reports/zh/)**：五篇核心论文，每篇开头有速览和示意图，结尾有术语小词典（[合订 PDF](reports/pdf/awesome_loop_transformer_report_zh.pdf)）。
- **[热门论文](popular.md)**：按本库论文之间的引用排名，包括领域内被引最多、上升最快和最新受关注的论文（英文）。
- **[博客文章](blogs.md)**：13 篇讲解、实测和讨论，并注明阅读时要注意什么（英文）。
- **[循环真的更好吗](evidence.md)**：循环模型与标准 Transformer 的对比，逐条注明匹配条件（英文）。
- **[开源模型与工具](models.md)**：循环次数、训练量和许可证（英文）。
- **幻灯片**：[在线版](https://asimfish.github.io/awesome_loop_transformer/slides/html/)、[可编辑 PPTX](slides/pptx/awesome_loop_transformer_slides_zh.pptx)、[英文 Beamer](slides/beamer/loop_transformer_slides.pdf)。
- **数据**：[CSV](data/papers.csv)、[JSON](data/library.json)、[BibTeX](data/papers.bib)、[Atom 订阅](https://asimfish.github.io/awesome_loop_transformer/feed.xml)。

时间有限时，5 分钟读下面的十条结论，30 分钟读综述第 1、4 节，2 小时读五篇逐篇解读。

## 近期发现

截至 2026 年 12 月，数字均由论文作者报告。

- **循环已进入主流模型。** [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) 把 24 层中的中间 12 层运行 3 次。
- **同等算力下可以胜出，但并非总是如此。** 69B 和 51B 的[循环 MoE](https://arxiv.org/abs/2611.34276) 胜过同预算基线；一项最大 3B 的[对照研究](https://arxiv.org/abs/2611.34821)则把这类收益归因于网络形状，而不是权重复用。
- **推理速度正在改善。** [LoopMax](https://arxiv.org/abs/2612.11533) 用浅层循环起草 token，报告相对自回归解码平均加速 9.9 倍。
- **一次循环不等于一步推理。** 在开源模型中，后面的循环只[改变 3%–22%](https://arxiv.org/abs/2612.25599) 的生成 token。
- **安全性随循环次数变化。** 只在最大深度上做对齐时，[一次循环](https://arxiv.org/abs/2612.32260)可能最缺乏保护。

详见[综述](survey/zh/survey_zh.md)。

## 先读这五篇

| 论文 | 一句话 | 解读 |
|---|---|---|
| Universal Transformers（2018） | 把 N 层换成同一层重复 T 次，加 ACT 自适应停机；bAbI 联合训练错误率 22.1 → 0.29 | [zh](reports/zh/01_universal_transformers.md) · [中译](papers/zh/1807.03819.zh.pdf) |
| Recurrent Depth / Huginn-3.5B（2025-02） | 800B token 训成 3.5B 循环模型，r 从 4 到 32 时 ARC-E 49.1 → 69.9；定名 recurrent depth | [zh](reports/zh/02_recurrent_depth_huginn.md) · [中译](papers/zh/2502.05171.zh.pdf) |
| Training-Free Looped Transformers（2026-05） | 一层 = ODE 的一步欧拉，正确的循环是细分步长；不训练即让 Qwen3-4B MMLU-Pro +2.64 | [zh](reports/zh/03_training_free_looped.md) · [中译](papers/zh/2605.23872.zh.pdf) |
| LoopCoder-v2（2026-06） | 并行循环 Transformer 中第二次循环几乎是全部：SWE-bench Verified 43.0 → 64.4 → 27.6 | [zh](reports/zh/04_loopcoder_v2.md) · [中译](papers/zh/2606.18023.zh.pdf) |
| Loop the Loopies!（2026-07） | layer-loop + 实测步时匹配 + 两次循环，循环 MoE 第一次在算力匹配下反超 Qwen3-30B-A3B | [zh](reports/zh/05_loop_the_loopies.md) · [中译](papers/zh/2607.16051.zh.pdf) |

## 十条结论（简版）

1. **训练算力相同时循环可以胜出，主要是在 MoE 模型中。** 但收益可能来自网络形状；普通稠密模型往往落后。
2. **两次循环是常见选择，不是定律。** 更好的设计在三到五次时仍有收益。
3. **算力受限时，循环中间的层。** 首尾各层分工专门，中间的层更容易复用。
4. **给已训练的模型加循环有用，但要把算力算进去。** 计入算力后，收益会缩小甚至消失。
5. **稳定训练的方法已经清楚得多。** 最基本的一条是把每次更新除以循环次数。
6. **代价主要在推理。** 用浅层循环做投机解码是目前加速最大的办法。
7. **循环和写出来的推理各有分工。** 一次循环不等于一步推理。
8. **循环处理知识，但不会存下更多知识。** 适合与专家、检索或长上下文搭配。
9. **任务是反复修正同一个答案时，循环可能最有效。** 例如三维重建。
10. **安全性取决于循环次数。** 模型可能运行的每个深度都要测试。

依据和出处见[综述](survey/zh/survey_zh.md)第 4 节，常见误读见附录 A。

## 参与

漏收论文或发现错误，欢迎[提 issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) 或 PR，流程见 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）。

最初的五篇论文来自微信文章[《刚刚，GPT-6 Astra 背后的 Loop 技术全被挖出来了》](https://mp.weixin.qq.com/s/7vEMyFVpf2O9WL4Lu4gSFQ)（PaperAgent，整理自 [@nrehiew_](https://x.com/nrehiew_/status/2095115984873062675) 的推文串）。

## 许可

文字、报告、幻灯与数据：CC BY 4.0；代码：MIT。原论文版权归作者；`papers/zh/` 的中译为学习用途的衍生作品。

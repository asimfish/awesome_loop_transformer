# Blog posts

[Back to the overview](README.md) · [Our own introduction](guide.md)

Posts that explain or test looped transformers in ways a paper abstract does not. Each one was opened and checked before it was listed, and the notes say what to keep in mind. Last checked on December 24, 2026.

## Learn the idea

- **[A Visual Guide to Looped Transformers](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-looped-transformers)** (Maarten Grootendorst, December 2026). More than 30 diagrams of how a looped model is built, why it needs stabilizing, and what happens to its cache. The best first read.
- **[Looped Transformers Explained](https://piszczek.pl/blog/looped-transformers-explained)** (Michał Piszczek, November 2026). Covers the mechanism, the evidence, and the costs, with interactive figures. It is careful about limits: loops save stored weights, not computation.
- **[Moving Beyond Translation with the Universal Transformer](https://research.google/blog/moving-beyond-translation-with-the-universal-transformer/)** (Stephan Gouws and Mostafa Dehghani, August 2018). Two of the authors introduce the original idea, and show why some words need more steps than others.
- **[Deep Equilibrium Models](https://implicit-layers-tutorial.org/deep_equilibrium_models/)** (Zico Kolter, David Duvenaud, and Matt Johnson, 2020). What happens if you loop until nothing changes, with the math and PyTorch code. It is written for readers comfortable with calculus, and predates looped language models.

## From the people who build them

- **[Parcae: Doing More with Fewer Parameters](https://sandyresearch.github.io/parcae/)** (Hayden Prairie, Zachary Novack, Taylor Berg-Kirkpatrick, and Dan Fu, April 2026). Explains why training a looped model can blow up, and one way to prevent it. Keep in mind: the headline comparison, 770M against 1.3B parameters, uses the same training data, not the same compute.
- **[Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/)** (Thinking Machines Lab, November 2026). How a lab chose which layers to loop, and whether the model's written reasoning stays readable as loops increase. Keep in mind: it is a launch post, and the benchmarks are the lab's own.

## Tests and analysis

- **[The Hidden Drivers of HRM's Performance on ARC-AGI](https://arcprize.org/blog/hrm-analysis)** (ARC Prize, August 2025). An outside test of a well-known recursive model, with code. A standard transformer of the same size comes within about 5 points, and training with repeated refinement matters more than the hierarchical design.
- **[Looped-GPT](https://sanyalsunny111.github.io/posts/2026-01-15-post1-looped-gpt/)** (Sunny Sanyal, January 2026). Small pretraining runs you can repeat, with code. The author also reports a negative result: at equal compute, a standard model trained on twice the data wins clearly. Keep in mind: no repeated runs are reported.
- **[LLM Neuroanatomy](https://dnhkng.github.io/posts/rys/)** (David Noel Ng, March 2026). Repeating seven middle layers of a 72B model, with no training, put it first on a public leaderboard. A good story about searching for the right layers. Keep in mind: it is one model, and the average score rose by 2.6%.
- **[Loop-Model FLOPs and Memory in an Ablation Chain](https://huskydoge.github.io/husky-blog/posts/recursive_models/loop-cost/)** (Benhao Huang, April 2026). Measures what each training choice costs in compute and memory, step by step. Keep in mind: it uses a toy model and does not measure accuracy.
- **[Why Looped Transformer Papers Seem to Contradict Each Other](https://huggingface.co/blog/Hoyant-Su/why-looped-transformer-papers-seem-to-contradict-e)** (Haoyang Su, December 2026). Sorts conflicting results into four trade-offs and links to open checkpoints. Keep in mind: it summarizes the author's own survey.

## Debate

- **[OpenAI Astra and Looped Transformers](https://sebastianraschka.com/blog/2026/openai-astra-looped-transformers.html)** (Sebastian Raschka, September 2026). A short, skeptical note: looping is just reusing layers, and should not get the credit for a good model.
- **[Recurrent KV-cache sharing may undermine the bounded-depth argument for CoT monitorability](https://www.lesswrong.com/posts/LaR7joZu4QyaM7hqq/recurrent-kv-cache-sharing-may-undermine-the-bounded-depth)** (MBaert, September 2026). Argues that sharing a cache across loops lets hidden reasoning grow with the length of the output, even if loops per token are capped. Keep in mind: what it infers about Astra is speculation from a small test, and the author later named another possible explanation.

Know a good one? [Open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) with the link and one sentence on what a reader learns from it.

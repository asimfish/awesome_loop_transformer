# Changelog

Notable changes to the collection, newest first. Dates are collection snapshots.

## 2027-01-02

- Reviewed the seven papers in the [weekly report](https://github.com/asimfish/awesome_loop_transformer/issues/7) and added six, each with the authors' code. The catalog now has 665 entries.
  - [Looped Weight-Space Programming](https://arxiv.org/abs/2612.41432): a language model writes the weights of looped transformers that run long algorithms.
  - [Good Readers Can Be Poor Writers](https://arxiv.org/abs/2612.41143): how reusing cached keys and values across loops changes the cache itself.
  - [Marlin](https://arxiv.org/abs/2612.39723): a memory that helps pretrained looped models combine two facts without writing out the steps.
  - [Polyphase Looped Language Models](https://arxiv.org/abs/2612.39608): predicts from several nearby states instead of one.
  - [RefractLoop](https://arxiv.org/abs/2612.38938): adaptive depth that leaves the shared cache unchanged.
  - [Reversal Blocking](https://arxiv.org/abs/2612.38583): which steps looped and standard models still have to write down.
- Left out ACE Music v1 Flash, because its authors withdrew the report on December 31. [data/skipped.csv](data/skipped.csv) records the reason.

## 2026-12-31

- Added [Read Once, Loop Many](https://arxiv.org/abs/2612.46794), on faster long-context decoding, with the authors' code. Thanks to [@ZhixuDu](https://github.com/ZhixuDu), one of its authors ([#20](https://github.com/asimfish/awesome_loop_transformer/pull/20)). The catalog now has 659 entries.
- Links whose address contains parentheses, such as many Wikipedia pages, now work in the introduction and are checked in full. Thanks to [@muhammadrauf786](https://github.com/muhammadrauf786) for the report and the fix ([#19](https://github.com/asimfish/awesome_loop_transformer/pull/19)).

## 2026-12-24

- **New [popular papers](popular.md) page.** It ranks papers by citations from the other papers in this collection, not by total citations, and lists the leaders, rising papers, new papers that are already noticed, and the top three in each topic. The website can sort by the same counts.
- **Added LoopTitan to the survey, introduction, and [comparison page](evidence.md).** It trains an unlooped control of the same shape and finds that the shape, not the reuse of weights, explains the gain of one looped mixture-of-experts recipe. The survey had said that no study separates the two.
- **New [blog posts](blogs.md) page:** 13 explainers, tests, and debates, each with what to keep in mind.
- **Animated overview diagram.** The hidden state now moves through the layers and loops back while the prediction sharpens. It stays still for readers who prefer reduced motion.
- Added 11 papers that the collection had missed, found by comparing it with [Awesome Loop Models](https://github.com/huskydoge/Awesome-Loop-Models). The catalog now has 658 entries.
- `python3 src/catalog.py citations` updates the counts from Semantic Scholar.

## 2026-12-23.2

- **New [introduction](guide.md).** It replaces the short reading guide and explains how looping works, how to choose a design, and how to compare fairly. It includes a small experiment of our own, with [code](examples/tiny_loop.py) that runs on a CPU: a looped model with a quarter of the parameters matches a standard one at following a chain, and recalls far fewer facts.
- **Second edition of the survey**, in [English](survey/en/survey_en.md) and [Chinese](survey/zh/survey_zh.md). One current text replaces the September survey and its two updates. It has ten updated takeaways, links to 94 papers, and a list of common misreadings. Appendix B lists what changed.
- Corrected older claims along the way. Gated looping of Qwen3-4B still gains at four loops. Loopie passes its baseline after about 600B tokens, not 800B. In LoopCoder-v2, the position offset outweighs the gain on every extra loop, not only from the third.

## 2026-12-23

- The README is now a short overview. The full paper list moved to [catalog.md](catalog.md), and each topic in the README has three papers to start with. The Chinese guide follows the same layout.
- Added [Does Looping Beat a Standard Transformer?](evidence.md), which collects comparisons at equal compute, at equal size, and after adding loops to a trained model.
- Checked every row of that page against the full papers and corrected 12. Truncate or Not? and Loop Scaling Laws favor standard models at equal compute, and looping results in vision are mixed. Thanks to [@limeefun](https://github.com/limeefun) for the correction that prompted this ([#13](https://github.com/asimfish/awesome_loop_transformer/pull/13)).
- Added section 11 to the survey in English and Chinese, covering November and December.
- Added declared licenses to the [model table](models.md), plus Dory2.0-4B and Accordion-v1.1.
- Added official code or model links for 18 papers.
- Added an Atom feed of recent papers and a sitemap.
- Added one paper, on self-assessment in looped language models. The catalog now has 647 entries.
- `src/catalog.py skip` records papers that were reviewed and left out in [data/skipped.csv](data/skipped.csv), so the weekly report lists each paper only until someone has looked at it.
- The browser's update filter is now "Recently added" and covers the 30 days before the snapshot.
- Rebuilt the report and survey PDFs, and added a December slide to the English and Chinese HTML decks. The PowerPoint deck still reflects the November 6 snapshot.

## 2026-12-22

### Papers

- Added 312 papers: 175 first posted since November 6 and 137 earlier papers that the collection had missed. The catalog now has 646 entries.
- Updated 10 titles that changed on arXiv and 12 venues for papers accepted since they were listed.
- Added code links for 71 existing entries, each checked against the repository's own README or the paper's abstract, and removed four links that no longer resolve.

### Reading and search

- The paper browser now shows abstracts, sorts by posting date, and can filter to papers added in the latest update.
- New logo, browser icon, and social card: three layers whose output feeds back to the input.
- The README opens with a short definition and routes for different readers, summarizes recent developments with sources, and lists each paper once under one of 13 topics.
- Added a BibTeX export and expanded the [model directory](models.md) from 9 to 23 entries, including serving and training tools.
- The Chinese guide is generated with the rest of the site, so its counts stay current.

### Maintenance

- `data/papers.csv` is now the only place to edit papers. `src/catalog.py` replaces `src/fetch_metadata.py` and its duplicate list, and can add papers, refresh metadata, find new papers, and check links.
- Pull requests run unit tests, a reproducible-build check, link and anchor checks, and browser tests. A weekly workflow reports new arXiv matches and missing links in one issue.
- Removed the five original paper PDFs, which arXiv's default license does not let this repository redistribute, and corrected `LICENSE`. Links now go to arXiv.
- Added issue forms, a pull request template, a code of conduct, and citation metadata.

## 2026-11-06

- Added 211 papers: 167 first posted from September to November and 44 earlier papers.
- Updated the survey (section 10), report PDFs, and slides.
- Redesigned the README and introduced the searchable English library.

## 2026-09-08

- Added at-a-glance boxes, diagrams, and glossaries to the core paper notes, plus timed reading routes.

## 2026-09-06

- First release: 122 papers, notes on five core papers in English and Chinese, a survey, and slides.

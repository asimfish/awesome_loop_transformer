# Contributing

Contributions should help readers find, understand, and compare research on looped transformers. You can [open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) without touching any code, or send a pull request as described below. Everyone taking part is expected to follow the [code of conduct](CODE_OF_CONDUCT.md).

## What belongs here

- Models that repeat layers with shared weights in depth, including universal, recurrent-depth, and recursive transformers.
- Compact recursive reasoners such as HRM and TRM.
- Methods for training, retrofitting, serving, or analyzing these models, and their applications.
- Latent chain-of-thought work only when it compares with or builds on looping.

Closed-loop control, agent loops, and recursion over prompts are out of scope, even when the title says "loop".

## Add a paper

You need Python 3.10 or later and no other packages.

```bash
python3 src/catalog.py add 2502.05171 \
  --category "Scaled Pretraining" \
  --code https://github.com/seal-rg/recurrent-pretraining
python3 src/generator.py
```

The first command fetches the title, authors, date, and abstract from arXiv. The second rebuilds the paper list, browser, and exports. Commit all changed files.

- Choose a topic from `topics` in [data/site.json](data/site.json). Repeat `--category` for secondary topics, with the primary topic first.
- Add `--venue ICLR --year 2027` for accepted papers. Use the main conference name, or a form such as `ICLR Workshop` or `EMNLP Findings`.
- Link only to code or models released by the authors.
- `--note` is optional: one factual sentence about the method and its scope, in English.
- For papers hosted outside arXiv, add a row to [data/papers.csv](data/papers.csv) by hand and leave the `arxiv` column empty.

`added` must not be later than `snapshot` in [data/site.json](data/site.json); move the snapshot forward when needed.

## Correct a paper

Edit its row in [data/papers.csv](data/papers.csv) and rebuild. Support corrections with a link to the source, and state the conditions for any numbers you quote.

## Which file to edit

| To change | Edit |
| --- | --- |
| Papers | [data/papers.csv](data/papers.csv) |
| Topics and their starting points, recent findings | [data/site.json](data/site.json) |
| Introduction | [guide.md](guide.md); its code must match [examples/tiny_loop.py](examples/tiny_loop.py) |
| Survey | [English](survey/en/survey_en.md) and [Chinese](survey/zh/survey_zh.md); keep the two in step |
| README layout | `build_readme` in [scripts/build_site.py](scripts/build_site.py) |
| Chinese guide | [data/readme_zh.md](data/readme_zh.md) |
| Models and tools | [models.md](models.md) |
| Comparisons with standard transformers | [evidence.md](evidence.md) |
| Blog posts | [blogs.md](blogs.md); read the post first, and add a note if its evidence is thin |
| Browser style and behavior | [assets/library.css](assets/library.css), [assets/library.js](assets/library.js) |
| Page structure | [scripts/build_site.py](scripts/build_site.py) |
| Animated overview diagram | [scripts/build_overview.py](scripts/build_overview.py) |
| Logo | `assets/logo.svg`, `assets/logo-dark.svg`, `assets/favicon.svg`, and `MARK` in [scripts/build_site.py](scripts/build_site.py) |
| Social card | [assets/banner.svg](assets/banner.svg), then render it to `assets/banner.png` at 1280 × 640 |
| English report diagrams | [scripts/build_english_figures.py](scripts/build_english_figures.py) |

Do not edit these generated files by hand: `README.md`, `README_zh.md`, `catalog.md`, `popular.md`, `index.html`, `guide.html`, `assets/abstracts.js`, `data/library.json`, `data/papers.bib`, `feed.xml`, `sitemap.xml`.

Keep the English pages in English, and label links to Chinese material as such.

## Check your change

```bash
python3 -m unittest discover tests
python3 scripts/check_library.py
```

Changes to the browser also need `node scripts/check_browser.cjs`, which requires Playwright and Chromium. Set `PLAYWRIGHT_MODULE` or `CHROME_BIN` to use existing installations. Pull requests run all of these checks and confirm that the generated files are up to date.

## For maintainers

- `python3 src/catalog.py refresh` updates titles, authors, and abstracts from arXiv and lists papers whose comments mention a venue.
- `python3 src/catalog.py discover --days 14` lists recent arXiv papers that nobody has reviewed.
- `python3 src/catalog.py skip 2612.00001 --reason "Agent loops"` records an out-of-scope paper in [data/skipped.csv](data/skipped.csv) so it is not listed again.
- `python3 src/catalog.py links` finds code links that no longer resolve.
- `python3 src/catalog.py citations` updates the counts behind [popular.md](popular.md). It takes several minutes, because Semantic Scholar limits anonymous requests. Run it about once a month, and after a large update.
- Move `snapshot` in [data/site.json](data/site.json) forward whenever you add papers. For a larger update, also refresh `highlights` and `date` in its `update` section, and add an entry to the [changelog](CHANGELOG.md).

The weekly maintenance workflow runs `discover` and `links` and keeps the results in one open issue.

### Rebuild the reports and slides

These files are built separately from the README and website.

| To rebuild | Run | Needs |
| --- | --- | --- |
| Survey and report PDFs | `bash scripts/build_pdfs.sh` | pandoc 3, XeLaTeX, Chromium, and Chinese fonts; set `CJK_FONT` and `MAIN_FONT` outside macOS |
| English slides | `xelatex loop_transformer_slides.tex`, twice, in `slides/beamer` | XeLaTeX |
| PDF of the Chinese HTML slides | `python3 scripts/export_slides.py` | Playwright and Chromium |
| Chinese PowerPoint | `bash scripts/build_pptx.sh` | `PPT_MASTER_HOME` |
| Chinese translations | `bash scripts/translate_papers.sh` | `SUPER_TRANSLATE_HOME` and a DeepSeek API key |

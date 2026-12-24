"""Build the README files, introduction page, exports, and offline paper browser.

Uses only the Python standard library. Edit data/site.json, data/papers.csv, or
data/readme_zh.md, then run src/generator.py. Repeated builds produce identical files.
"""
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
import csv
import html
import json
import re
import runpy
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "data/site.json").read_text(encoding="utf-8"))
REPO_URL = "https://github.com/asimfish/" + CONFIG["repo"]
SITE_URL = "https://asimfish.github.io/" + CONFIG["repo"] + "/"
RECENT_SINCE = (date.fromisoformat(CONFIG["snapshot"]) - timedelta(days=30)).isoformat()
CITATIONS = json.loads((ROOT / "data/citations.json").read_text(encoding="utf-8"))
COUNTED = date.fromisoformat(CITATIONS["date"])
AREA = {topic["name"]: topic["area"] for topic in CONFIG["topics"]}
CJK = re.compile(r"[\u3400-\u9fff]")
CORE_NOTES = {
    "1807.03819": ("01_universal_transformers", "A shared transformer block with optional adaptive computation time."),
    "2502.05171": ("02_recurrent_depth_huginn", "Recurrent-depth pretraining with a variable amount of latent computation at inference."),
    "2605.23872": ("03_training_free_looped", "A training-free route to repeated computation in a pretrained transformer."),
    "2606.18023": ("04_loopcoder_v2", "Parallel looping for coding models, with explicit compute and latency trade-offs."),
    "2607.16051": ("05_loop_the_loopies", "Studies loop granularity and mixture-of-experts models under matched training budgets."),
}
TEX_SYMBOLS = {
    "times": "×", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "ll": "≪", "gg": "≫", "approx": "≈",
    "sim": "~", "cdot": "·", "circ": "°", "to": "→", "in": "∈", "ell": "ℓ", "varphi": "φ",
    "varepsilon": "ε", "log": "log", "exp": "exp", "max": "max", "sum": "Σ", "mid": "|", "top": "⊤",
}
SUPERSCRIPTS = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")


def esc(value):
    return html.escape(str(value), quote=True)


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def plain_text(value):
    """Turn the light TeX markup used in arXiv titles and abstracts into readable text."""
    value = re.sub(r"\\(?:textbf|textit|emph|textsc|texttt|text|underline|mathsf|mathcal|mathrm|mathbb)\s*\{([^{}]*)\}", r"\1", value)
    value = re.sub(r"\\([a-zA-Z]+)(?![a-zA-Z])", lambda m: TEX_SYMBOLS.get(m[1], m[0]), value)
    value = re.sub(r"\^\{?([0-9+-]+)\}?", lambda m: m[1].translate(SUPERSCRIPTS), value)
    value = re.sub(r"\^\{?°\}?", "°", value)
    value = re.sub(r"\\([%$&#_{}])", r"\1", value.replace("$", ""))
    return re.sub(r"\s+", " ", value.replace("~\\", " \\")).strip()


def load_papers():
    with (ROOT / "data/papers.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    papers = []
    for row in rows:
        tags = [c.strip() for c in row["category"].split(";") if c.strip() != "Core Papers"]
        unknown = [tag for tag in tags if tag not in AREA]
        if unknown or not tags:
            raise ValueError(f'Unknown or missing category {unknown}: {row["title"]}')
        links = [{"label": "Paper", "url": row["link"]}]
        if row["code"]:
            links.append({"label": "Model" if "huggingface.co/" in row["code"] else "Code", "url": row["code"]})
        core = row["note"] == "core"
        summary = "" if core else row["note"]
        if core:
            note, summary = CORE_NOTES[row["arxiv"]]
            links += [{"label": "Notes", "url": f"reports/en/{note}.md"},
                      {"label": "PDF", "url": "https://arxiv.org/pdf/" + row["arxiv"]}]
        areas = list(dict.fromkeys(AREA[tag] for tag in tags))
        papers.append({
            "id": "loop-" + (row["arxiv"].strip() or slug(row["title"])), "title": plain_text(row["title"]).rstrip("."),
            "year": int(row["year"]), "venue": row["publisher"], "authors": row["authors"],
            "published": row["published"], "added": row["added"], "arxiv": row["arxiv"],
            "links": links, "core": core, "category": areas[0], "categories": areas, "tags": tags,
            "summary": summary, "kind": "Survey" if "Surveys" in tags else "Paper",
        })
    add_citations(papers)
    # Core readings keep their catalog order; everything else is newest first.
    core = [p for p in papers if p["core"]]
    return core + sorted((p for p in papers if not p["core"]), key=lambda p: (p["published"], p["id"]), reverse=True)


def add_citations(papers):
    """Count citations in total, from this collection, and from its papers of the past 90 days."""
    cited_by, published = defaultdict(set), {p["arxiv"]: p["published"] for p in papers if p["arxiv"]}
    for source, info in CITATIONS["papers"].items():
        for target in info["cites"]:
            cited_by[target].add(source)
    since = (COUNTED - timedelta(days=90)).isoformat()
    for p in papers:
        sources = cited_by[p["arxiv"]] & published.keys() if p["arxiv"] else set()
        p["cited_here"] = len(sources)
        p["cited_recently"] = sum(published[s] >= since for s in sources)
        p["cited_total"] = CITATIONS["papers"].get(p["arxiv"], {}).get("total", 0)


def popular(papers, days=None, key="cited_here", count=10):
    """The most cited papers, optionally only those posted in the past `days` days."""
    since = (COUNTED - timedelta(days=days)).isoformat() if days else ""
    group = [p for p in papers if p["published"] >= since and p[key]]
    return sorted(group, key=lambda p: (-p[key], -p["cited_here"], -p["cited_total"], p["title"]))[:count]


def validate(papers, abstracts):
    def require(condition, message, paper):
        if not condition:
            raise ValueError(f'{message}: {paper["title"]}')
    ids = Counter(p["id"] for p in papers)
    titles = Counter(slug(p["title"]) for p in papers)
    for p in papers:
        require(ids[p["id"]] == 1, "Duplicate paper ID", p)
        require(titles[slug(p["title"])] == 1, "Duplicate title", p)
        require(p["authors"], "Missing authors", p)
        require(not CJK.search(json.dumps(p, ensure_ascii=False)), "Non-English catalog text", p)
        for field in ("published", "added"):
            if p[field] or field == "published":
                date.fromisoformat(p[field])
        require(p["year"] >= int(p["published"][:4]), "Year precedes the first preprint", p)
        require(not p["added"] or p["added"] <= CONFIG["snapshot"], "Added after the collection snapshot in data/site.json", p)
        if p["arxiv"]:
            require(p["links"][0]["url"] == "https://arxiv.org/abs/" + p["arxiv"], "Link does not match the arXiv ID", p)
            require(abstracts.get(p["arxiv"]), "Missing abstract (run src/catalog.py refresh)", p)
        for link in p["links"]:
            url = link["url"]
            require(not url.startswith(REPO_URL), "A paper link points to this repository", p)
            if url.startswith("https://"):
                continue
            require("://" not in url, "Use an https link", p)
            require(not url.startswith(("/", "\\")) and ".." not in Path(url).parts, "Unsafe local link", p)
            require((ROOT / url).exists(), "Missing local file " + url, p)


def site_url(url):
    if not url.startswith(("https://", "http://")) and url.endswith((".md", ".csv", ".bib", ".py")):
        return REPO_URL + "/blob/main/" + url
    return url


def html_links(links):
    return "".join(f'<a href="{esc(site_url(l["url"]))}">{esc(l["label"])}<span aria-hidden="true"> ↗</span></a>' for l in links)


def md_links(links):
    return " · ".join(f'[{l["label"]}]({l["url"]})' for l in links)


def when(p):
    """Show the month for preprints and the venue year for published work."""
    return p["published"][:7] if p["venue"] in ("arXiv", "Figshare", "Preprints.org") else p["year"]


def article(p):
    core = '<span class="core-label">Core reading</span>' if p["core"] else ""
    summary = f'\n  <p class="summary">{esc(p["summary"])}</p>' if p["summary"] else ""
    abstract = (f'\n  <details class="abstract js-only" data-abstract="{esc(p["arxiv"])}"><summary>Abstract</summary><p></p></details>'
                if p["arxiv"] else "")
    cited = f' · Cited by {p["cited_here"]} here, {p["cited_total"]:,} in total' if p["cited_total"] else ""
    return f'''<article class="paper" id="{esc(p["id"])}" data-id="{esc(p["id"])}">
  <div class="paper-top"><span class="paper-meta">{esc(when(p))} / {esc(p["venue"])} / {esc(p["kind"])}</span>
  {core}</div>
  <h3><a href="{esc(site_url(p["links"][0]["url"]))}">{esc(p["title"])}</a></h3>
  <p class="authors">{esc(p["authors"])}</p>{summary}{abstract}
  <div class="paper-bottom"><div class="paper-links">{html_links(p["links"])}</div>
  <button class="save js-only" type="button" data-save="{esc(p["id"])}" aria-pressed="false" aria-label="Save: {esc(p["title"])}">Save</button></div>
  <p class="tags">{esc(" · ".join(p["tags"]))}{cited}</p>
</article>'''


# The same shapes as assets/logo.svg, colored by the page style.
MARK = ('<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><path d="M38 14.5H43A13.5 13.5 0 0 1 56.5 28V36A13.5 13.5 0 0 1 43 49.5H38"/>'
        + "".join(f'<rect x="5" y="{y}" width="36" height="12" rx="4"/>' for y in (8.5, 26, 43.5)) + "</svg>")


def document(title, body, page, scripts=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{esc(CONFIG["description"])}">
<meta name="color-scheme" content="light">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(CONFIG["description"])}">
<meta property="og:url" content="{esc(SITE_URL + page)}">
<meta property="og:image" content="{SITE_URL}assets/banner.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="{esc(CONFIG["title"])}">
<meta name="twitter:card" content="summary_large_image">
<title>{esc(title)}</title>
<link rel="canonical" href="{esc(SITE_URL + page)}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/atom+xml" title="New papers" href="feed.xml">
<link rel="stylesheet" href="assets/library.css">
</head>
<body style="--accent: {CONFIG["accent"]}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner">
<a class="brand" href="index.html">{MARK}{esc(CONFIG["brand"])}</a>
<nav aria-label="Main navigation"><a href="index.html#library">Library</a><a href="guide.html">Introduction</a><a href="{REPO_URL}">GitHub <span aria-hidden="true">↗</span></a></nav>
</div></header>
{body}
<footer class="site-footer"><span>{esc(CONFIG["title"])}<br><small>Collection snapshot: {esc(CONFIG["snapshot"])} · <a href="LICENSE">CC BY 4.0</a></small></span><a href="#main">Back to top ↑</a></footer>
{scripts}
</body>
</html>
'''


OVERVIEW_ALT = "Input passes through the same three layers r times, feeding the hidden state back each time, before the output."


def overview():
    """Horizontal diagram: the logo's three layers with their output fed back to the input."""
    slabs = "".join(f'<rect x="{x}" y="112" width="84" height="116" rx="12" fill="#f6f5ed"/>'
                    f'<text x="{x + 42}" y="164" font-size="17">Layer</text><text x="{x + 42}" y="194" font-size="24" font-weight="700">{n}</text>'
                    for n, x in enumerate((406, 508, 610), 1))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="310" viewBox="0 0 1100 310" role="img" aria-labelledby="title">
<title id="title">{esc(OVERVIEW_ALT)}</title>
<rect width="1100" height="310" rx="16" fill="#132d35"/>
<g font-family="Lato, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif" text-anchor="middle">
<g fill="none" stroke-width="3" stroke="#9bb8bf"><path d="M256 170H384M716 170H828"/></g>
<g fill="none" stroke-width="7" stroke="#63c7b2"><path d="M694 170H720A20 20 0 0 0 740 150V98A20 20 0 0 0 720 78H380A20 20 0 0 0 360 98V150A20 20 0 0 0 380 170H392"/></g>
<path d="M390 159L404 170L390 181Z" fill="#63c7b2" stroke="#63c7b2" stroke-width="2" stroke-linejoin="round"/>
<path d="M828 160L842 170L828 180Z" fill="#9bb8bf"/>
<g fill="#1e3b44" stroke="#5d8588" stroke-width="1.5"><rect x="66" y="122" width="190" height="96" rx="12"/><rect x="844" y="122" width="190" height="96" rx="12"/></g>
<g fill="#f6f5ed"><text x="161" y="166" font-size="24" font-weight="700">Input</text><text x="939" y="166" font-size="24" font-weight="700">Output</text></g>
<g fill="#c7d8da" font-size="17"><text x="161" y="194">token embeddings</text><text x="939" y="194">next-token scores</text></g>
<g fill="#182c33">{slabs}</g>
<text x="550" y="54" fill="#8fd6c6" font-size="21" font-weight="700">Loop r times with the same weights</text>
<text x="550" y="276" fill="#c7d8da" font-size="19">3 stored layers × r loops = 3r layers of computation</text>
</g></svg>
'''


def mobile_overview():
    """Vertical version for narrow screens."""
    bars = "".join(f'<rect x="70" y="{y}" width="230" height="56" rx="12" fill="#f6f5ed"/>'
                   f'<text x="185" y="{y + 36}" fill="#182c33" font-size="23" font-weight="700">Layer {n}</text>' for n, y in enumerate((142, 212, 282), 1))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="530" viewBox="0 0 480 530" role="img" aria-labelledby="title">
<title id="title">{esc(OVERVIEW_ALT)}</title>
<rect width="480" height="530" rx="16" fill="#132d35"/>
<g font-family="Lato, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif" text-anchor="middle">
<path d="M185 92V130M185 338V380" stroke="#9bb8bf" stroke-width="3"/><path d="M175 128L185 141L195 128ZM175 378L185 391L195 378Z" fill="#9bb8bf"/>
<path d="M300 310H336A20 20 0 0 0 356 290V190A20 20 0 0 0 336 170H316" fill="none" stroke="#63c7b2" stroke-width="8"/>
<path d="M317 158L302 170L317 182Z" fill="#63c7b2" stroke="#63c7b2" stroke-width="2" stroke-linejoin="round"/>
<g fill="#1e3b44" stroke="#5d8588" stroke-width="1.5"><rect x="70" y="34" width="230" height="58" rx="12"/><rect x="70" y="392" width="230" height="58" rx="12"/></g>
<g fill="#f6f5ed" font-size="23" font-weight="700"><text x="185" y="71">Input</text><text x="185" y="429">Output</text></g>
{bars}
<g fill="#8fd6c6" font-size="22" font-weight="700" text-anchor="start"><text x="374" y="226">Loop</text><text x="374" y="254">r times</text></g>
<text x="240" y="496" fill="#c7d8da" font-size="18">3 stored layers × r loops = 3r layers of computation</text>
</g></svg>
'''


def title_link(p):
    title = re.sub(r"([\\\[\]|*_`<])", r"\\\1", p["title"])
    return f'[{title}]({p["links"][0]["url"]})'


def entry(p):
    return " · ".join([f'- {title_link(p)} ({p["venue"]}, {when(p)})'] + [md_links([l]) for l in p["links"][1:]]) + "\n"


def count_rows(name, pattern=r"\| \S.*https://"):
    """Count the table rows that link to a source in a hand-written page."""
    return len(re.findall("^" + pattern, (ROOT / name).read_text(encoding="utf-8"), re.M))


def build_readme(papers):
    c = CONFIG
    primary = Counter(p["tags"][0] for p in papers)
    url = {p["id"].removeprefix("loop-"): p["links"][0]["url"] for p in papers}
    core = "".join(f'{i}. **{title_link(p)}** ({p["venue"]}, {when(p)}). {p["summary"]} '
                   f'{md_links(l for l in p["links"][1:] if l["label"] != "PDF")}\n' for i, p in enumerate((p for p in papers if p["core"]), 1))
    topics = "".join(f'| [{t["label"]}](catalog.md#{slug(t["name"])}) | {primary[t["name"]]} | '
                     f'{" · ".join(f"[{label}]({url[key]})" for label, key in t["start"])} |\n' for t in c["topics"])
    highlights = "".join(f"- {item}\n" for item in c["update"]["highlights"])
    posts = count_rows("blogs.md", r"- \*\*\[.*https://")
    lists = (popular(papers, count=5), popular(papers, 365, "cited_recently", 5), popular(papers, 90, count=5))
    ranks = "".join("| " + " | ".join(f'[{short_name(p)}]({p["links"][0]["url"]})' for p in row) + " |\n" for row in zip(*lists))
    return f'''<p align="center">
  <a href="{SITE_URL}"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="{c["title"]}" width="540">
  </picture></a>
</p>

<p align="center">Papers, open models, and guides on transformers that run the same layers more than once.</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="catalog.md"><img src="https://img.shields.io/badge/papers-{len(papers)}-17675d" alt="{len(papers)} papers"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/updated-{c["snapshot"].replace("-", "--")}-17675d" alt="Updated {c["snapshot"]}"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC_BY_4.0-596d75" alt="License: CC BY 4.0"></a>
</p>

<p align="center">
  <a href="{SITE_URL}"><b>Search the papers</b></a> · <a href="guide.md">Introduction</a> · <a href="CONTRIBUTING.md">Contribute</a> · <a href="README_zh.md">Chinese guide</a>
</p>

A **looped transformer** applies the same layers several times to the same tokens. Depth, and therefore computation, can grow without adding parameters, and some models let you choose the number of loops at inference. The idea is also called recurrent depth, a universal transformer, or recursive reasoning.

<picture>
  <source media="(max-width: 540px)" srcset="assets/overview-mobile.svg">
  <img src="assets/overview.svg" alt="{OVERVIEW_ALT}" width="100%">
</picture>

## What's inside

- **[Introduction](guide.md)**: the idea in ten minutes, with a small experiment you can run.
- **[Paper browser]({SITE_URL})**: search {len(papers)} papers by title, author, or topic, and read the abstracts. There is also a [plain list](catalog.md).
- **[Does looping win?](evidence.md)** {count_rows("evidence.md")} comparisons with standard transformers, with what each one holds equal.
- **[Survey](survey/en/survey_en.md)**: what the research shows so far, in ten takeaways, and what is still open.
- **[Open models and tools](models.md)**: {count_rows("models.md")} releases, with loop counts and licenses.
- **[Blog posts](blogs.md)**: {posts} explainers and hands-on tests, with what to keep in mind about each.
- **[Slides](slides/beamer/loop_transformer_slides.pdf)**: a ready-made talk.
- **Data**: [CSV](data/papers.csv), [JSON](data/library.json), [BibTeX](data/papers.bib), and an [Atom feed]({SITE_URL}feed.xml) of new papers.

## Recent findings

As of {c["update"]["date"]}. Figures are the authors' own.

{highlights}
The [survey](survey/en/survey_en.md) has the details, and the [changelog](CHANGELOG.md) lists what was added.

## Five papers to read first

{core}
## Popular papers

Ranked by citations from the other papers in this collection, which shows influence in this field better than total counts do. See the [full rankings](popular.md), including the top papers in each topic.

| Most cited in the field | Rising this year | New and noticed |
| --- | --- | --- |
{ranks}
## Papers by topic

Each topic links to its full list. The papers on the right are good starting points.

| Topic | Papers | Start with |
| --- | ---: | --- |
{topics}
## Contributing

Know a missing paper, or found a mistake? [Open an issue]({REPO_URL}/issues/new/choose), or send a pull request: one command adds a paper from its arXiv ID. The [contribution guide](CONTRIBUTING.md) explains how, and [starter tasks]({REPO_URL}/contribute) are a good way in.

## Citation

```bibtex
@misc{{{c["repo"]}_2026,
  title = {{{c["title"]}}},
  author = {{{{Repository contributors}}}},
  year = {{2026}},
  url = {{{REPO_URL}}}
}}
```

Text and data are available under [CC BY 4.0](LICENSE), and code under the MIT License. Papers and third-party software keep their own licenses.
'''


def build_catalog(papers):
    """The full paper list, grouped by topic. Nothing is collapsed, so the browser's page search works."""
    c = CONFIG
    groups = {t["name"]: [p for p in papers if p["tags"][0] == t["name"]] for t in c["topics"]}
    out = [f'''# All papers

[Back to the overview](README.md) · [Search with abstracts and filters]({SITE_URL}#library)

{len(papers)} papers, each listed once under its main topic, newest first. Preprints show the month they were first posted; published papers show the venue year.

The collection covers models that repeat layers with shared weights, compact recursive reasoners, and methods for training, serving, or analyzing them. Work on latent chain-of-thought is included only when it compares with or builds on looping. Inclusion is not an endorsement: most entries are preprints.

''']
    for area, _ in c["categories"]:
        out.append(f"- **{area}:** " + ", ".join(f'[{name}](#{slug(name)}) ({len(group)})' for name, group in groups.items() if AREA[name] == area) + "\n")
    for topic in c["topics"]:
        out.append(f'\n<a id="{slug(topic["name"])}"></a>\n\n## {topic["name"]}\n\n{topic["scope"]}\n\n')
        out += [entry(p) for p in groups[topic["name"]]]
        out.append("\n[Back to the topics](#all-papers)\n")
    out.append(f'''
## Related lists

{" · ".join(f"[{label}]({url})" for label, url in c["related_lists"])}
''')
    return "".join(out)


def short_name(p):
    """A name for tight spaces: the label used in the topic table, or the title up to its first colon or question mark."""
    labels = {key: label for topic in CONFIG["topics"] for label, key in topic["start"]}
    return labels.get(p["arxiv"]) or re.match(r"[^:?]+\??", p["title"])[0]


def build_popular(papers):
    """Rankings by citations from other papers in the collection."""
    def table(group, column="Cited here", key="cited_here"):
        rows = "".join(f'| {n} | {title_link(p)} ({p["published"][:7]}) | {p[key]:,} | {p["cited_total"]:,} |\n' for n, p in enumerate(group, 1))
        return f"| | Paper | {column} | All citations |\n| ---: | --- | ---: | ---: |\n{rows}"
    total = max(papers, key=lambda p: p["cited_total"])
    unlisted = sum(not info["has_references"] for info in CITATIONS["papers"].values())
    topics = "".join(f'| [{t["label"]}](catalog.md#{slug(t["name"])}) | '
                     + "<br>".join(f'{title_link(p)} ({p["cited_here"]})' for p in popular([p for p in papers if p["tags"][0] == t["name"]], count=3)) + " |\n"
                     for t in CONFIG["topics"])
    return f'''# Popular papers

[Back to the overview](README.md) · [Sort all papers by citations]({SITE_URL}?sort=cited#library)

Which papers matter most to research on looped transformers? Total citations can mislead. {title_link(total)} has {total["cited_total"]:,}, but only {total["cited_here"]} come from papers in this collection. These lists count **citations from the other papers here**, and show the total next to it.

Counted on {COUNTED:%B} {COUNTED.day}, {COUNTED.year}, with data from [Semantic Scholar](https://www.semanticscholar.org).

## Most cited in the field

{table(popular(papers, count=15))}
## Rising

Posted in the past 12 months, ranked by citations from papers of the past 90 days.

{table(popular(papers, 365, "cited_recently"), "Cited in the past 90 days", "cited_recently")}
## New and noticed

Posted in the past 90 days.

{table(popular(papers, 90))}
## Most cited in each topic

The number is citations from papers in this collection.

| Topic | Papers |
| --- | --- |
{topics}
## Reading these lists

- **Citations show attention, not quality.** The [comparison page](evidence.md) covers what the results support.
- **New papers have had less time to be cited.** The second and third lists allow for that.
- **Counts are slightly low.** Semantic Scholar has no reference list for {unlisted} of these papers, so whatever they cite is missing. Papers published outside arXiv are not counted.
'''


def build_readme_zh(papers):
    values = {"N_PAPERS": len(papers), "N_CATEGORIES": len(CONFIG["topics"]), "UPDATED": CONFIG["snapshot"],
              "UPDATED_BADGE": CONFIG["snapshot"].replace("-", "--")}
    text = (ROOT / "data/readme_zh.md").read_text(encoding="utf-8")
    text = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: str(values[m[1]]), text)
    return "<!-- Generated from data/readme_zh.md. Do not edit README_zh.md by hand. -->\n\n" + text


def build_bibtex(papers):
    def field(value):
        return re.sub(r"([&%#_])", r"\\\1", value)
    out = []
    for p in papers:
        surname = unicodedata.normalize("NFKD", p["authors"].split(", ")[0].split()[-1]).encode("ascii", "ignore").decode().lower()
        key = (re.sub(r"[^a-z]", "", surname) or "paper") + str(p["year"]) + "_" + (p["arxiv"] or p["published"])
        lines = [f'  title = {{{{{field(p["title"])}}}}}', f'  author = {{{" and ".join(p["authors"].split(", "))}}}',
                 f'  year = {{{p["year"]}}}']
        if p["arxiv"]:
            lines += [f'  eprint = {{{p["arxiv"]}}}', "  archivePrefix = {arXiv}"]
        if p["venue"] != "arXiv":
            lines.append(f'  note = {{{field(p["venue"])} {p["year"]}}}')
        lines.append(f'  url = {{{p["links"][0]["url"]}}}')
        out.append(f"@misc{{{key},\n" + ",\n".join(lines) + "\n}\n")
    return "\n".join(out)


def build_feed(papers):
    """Atom feed of the 50 most recently posted papers."""
    recent = sorted(papers, key=lambda p: (p["published"], p["id"]), reverse=True)[:50]
    out = [f'''<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<title>{esc(CONFIG["title"])}: new papers</title>
<subtitle>{esc(CONFIG["short"])}</subtitle>
<id>{SITE_URL}feed.xml</id>
<link rel="self" type="application/atom+xml" href="{SITE_URL}feed.xml"/>
<link rel="alternate" type="text/html" href="{SITE_URL}"/>
<updated>{CONFIG["snapshot"]}T00:00:00Z</updated>
''']
    for p in recent:
        authors = "".join(f"<author><name>{esc(name)}</name></author>" for name in p["authors"].split(", "))
        tags = "".join(f'<category term="{esc(tag)}"/>' for tag in p["tags"])
        out.append(f'''<entry>
<title>{esc(p["title"])}</title>
<id>{esc(p["links"][0]["url"])}</id>
<link href="{esc(p["links"][0]["url"])}"/>
<published>{p["published"]}T00:00:00Z</published>
<updated>{max(p["published"], p["added"])}T00:00:00Z</updated>
{authors}{tags}
<summary>{esc(" · ".join(p["tags"]))}</summary>
</entry>
''')
    return "".join(out) + "</feed>\n"


def build_sitemap():
    pages = ("", "guide.html", "slides/html/")
    urls = "".join(f'<url><loc>{SITE_URL}{page}</loc></url>\n' for page in pages)
    return f'<?xml version="1.0" encoding="utf-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


def inline(text):
    """Render bold, italics, code, images, and links from Markdown."""
    def link(m):
        url = m[2].removeprefix(SITE_URL)
        # Pages in this repository open on GitHub; pages of this website stay on it.
        return f'<a href="{esc(site_url(url or "index.html"))}">{m[1]}</a>'
    parts = re.split(r"(`[^`]+`)", text)
    for n, part in enumerate(parts):
        if part.startswith("`"):
            parts[n] = f"<code>{esc(part[1:-1])}</code>"
            continue
        part = esc(part).replace("&#x27;", "'").replace("&quot;", '"')
        part = re.sub(r"!\[([^]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', part)
        part = re.sub(r"\[([^]]+)\]\(([^)]+)\)", link, part)
        part = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", part)
        parts[n] = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<em>\1</em>", part)
    return "".join(parts)


def render_markdown(source):
    """Convert the Markdown used in guide.md: headings, paragraphs, lists, tables, and code blocks."""
    out = []
    for block in re.findall(r"```.*?```|(?:(?!```)[^\n]+\n?)+", source, re.S):
        block = block.strip("\n")
        lines = block.split("\n")
        if block.startswith("```"):
            out.append(f"<pre tabindex=\"0\"><code>{esc(chr(10).join(lines[1:-1]))}</code></pre>")
        elif heading := re.match(r"(#{1,3}) (.+)", block):
            level, text = len(heading[1]), heading[2]
            out.append(f'<h{level} id="{slug(text)}">{inline(text)}</h{level}>')
        elif lines[0].startswith("|"):
            rows = [[inline(cell.strip()) for cell in line.strip("|").split("|")] for line in lines]
            head = "".join(f'<th scope="col">{cell}</th>' for cell in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows[2:])
            out.append(f'<div class="table-wrap" tabindex="0"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif marker := re.match(r"(- |\d+\. )", block):
            tag = "ul" if marker[1] == "- " else "ol"
            items = "".join(f"<li>{inline(re.sub(r'^(- |[0-9]+[.] )', '', line))}</li>" for line in lines)
            out.append(f"<{tag}>{items}</{tag}>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)


def build_guide():
    """guide.md is written by hand; this renders it for the website."""
    source = (ROOT / "guide.md").read_text(encoding="utf-8")
    body = render_markdown(source.replace("[Back to the overview](README.md)\n\n", ""))
    title = source.split("\n", 1)[0].lstrip("# ")
    return document(title, f'<main id="main" class="guide">\n{body}\n</main>', "guide.html")


def build_index(papers):
    c = CONFIG
    counts = Counter(area for p in papers for area in p["categories"])
    total = len(papers)
    years = "".join(f"<option>{y}</option>" for y in sorted({p["year"] for p in papers}, reverse=True))
    kinds = "".join(f"<option>{esc(k)}</option>" for k in sorted({p["kind"] for p in papers}))
    sidebar = f'<button type="button" class="category active" data-category="" aria-pressed="true"><span>All topics</span><span>{total}</span></button>'
    sidebar += "".join(f'<button type="button" class="category" data-category="{esc(name)}" aria-pressed="false"><span>{esc(name)}</span><span>{counts[name]}</span></button>' for name, _ in c["categories"])
    body = f'''<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-copy"><p class="eyebrow">{esc(c["eyebrow"])}</p><h1 id="hero-title">{esc(c["headline"]).replace(chr(10), "<br>")}</h1><p class="lead">{esc(c["description"])}</p><div class="hero-actions"><a class="primary-link" href="#library">Explore the library ↓</a><a href="guide.html">Follow the reading guide →</a></div></div>
  <div class="collection-stats" aria-label="Collection overview"><div><strong>{total}</strong><span>curated references</span></div><div><strong>{len(c["categories"]):02d}</strong><span>research areas</span></div><p>Collection snapshot<br><time datetime="{esc(c["snapshot"])}">{esc(c["snapshot"])}</time></p></div>
</section>
<figure class="overview"><picture><source media="(max-width: 540px)" srcset="assets/overview-mobile.svg"><img src="assets/overview.svg" width="1100" height="310" alt="{OVERVIEW_ALT}"></picture></figure>
<section class="library" id="library" aria-labelledby="library-title">
<aside class="topic-panel js-only"><p class="eyebrow">Browse by topic</p><div class="categories" role="group" aria-label="Research topics">{sidebar}</div><p class="sidebar-note">One collection, several ways in.<br><a href="guide.html">Start with the introduction →</a></p></aside>
<div class="library-main">
<div class="section-heading"><div><p class="eyebrow">The collection</p><h2 id="library-title">Research library</h2></div><button id="share" class="text-button js-only" type="button">Copy filter link ↗</button></div>
<div class="controls js-only">
<label class="search-label" for="search">Search the collection</label><div class="search-wrap"><span aria-hidden="true">⌕</span><input id="search" type="search" placeholder="Search titles, authors, topics…" autocomplete="off" aria-keyshortcuts="/"><kbd aria-hidden="true">/</kbd></div>
<div class="filter-row"><label>Year<select id="year"><option value="">All years</option>{years}</select></label><label>Resource<select id="kind"><option value="">All resources</option>{kinds}</select></label><label>Sort<select id="sort"><option value="recommended">Reading order</option><option value="newest">Newest first</option><option value="oldest">Oldest first</option><option value="cited">Most cited in the field</option><option value="rising">Rising this year</option><option value="title">Title A–Z</option></select></label></div>
<div class="toggle-row"><label><input type="checkbox" id="core"> Core readings <span>{sum(p["core"] for p in papers)}</span></label><label><input type="checkbox" id="recent"> Recently added <span>{sum(p["added"] >= RECENT_SINCE for p in papers)}</span></label><label><input type="checkbox" id="code"> With code</label><label><input type="checkbox" id="saved"> Saved <span id="saved-count">0</span></label><button id="reset" type="button" class="text-button">Reset filters</button></div>
</div>
<div class="results-bar"><p id="result-count" role="status" aria-live="polite">{total} references</p><p id="active-topic">All topics</p></div>
<noscript><p>All references are listed below. Enable JavaScript for search, filters, abstracts, and saved readings.</p></noscript>
<div id="papers">{"".join(article(p) for p in papers)}</div>
<div id="empty" class="empty" hidden><h3>No matching references</h3><p>Try a broader search or clear the filters. Save a reference to add it to your reading list.</p><button type="button" id="empty-reset" class="primary-link">Clear all filters</button></div>
<button type="button" id="more" class="load-more js-only" hidden>Show more references</button>
<p class="catalog-note">Preprints show the month they were first posted; published papers show the venue year. Download the catalog as <a href="data/papers.csv">CSV</a>, <a href="data/library.json">JSON</a>, or <a href="data/papers.bib">BibTeX</a>.</p>
</div>
</section>
</main>
<div id="notice" class="notice" role="status" aria-live="polite" hidden></div>
<dialog id="share-dialog"><form method="dialog"><h2>Share this view</h2><p>Copy this link to keep your search and filters.</p><label for="share-url">Filter link</label><input id="share-url" readonly><button type="submit" class="primary-link">Done</button></form></dialog>'''
    keys = ("id", "title", "year", "venue", "authors", "published", "added", "links", "core", "categories", "tags", "summary", "kind", "cited_here", "cited_recently", "cited_total")
    payload = json.dumps({"repo": c["repo"], "recentSince": RECENT_SINCE, "yearAgo": (COUNTED - timedelta(days=365)).isoformat(), "papers": [{k: p[k] for k in keys} for p in papers]}, ensure_ascii=False).replace("<", "\\u003c")
    scripts = f'<script type="application/json" id="catalog">{payload}</script><script src="assets/library.js" defer></script>'
    return document(c["title"], body, "", scripts)


def main():
    runpy.run_path(str(ROOT / "scripts/build_english_figures.py"), run_name="__main__")
    papers = load_papers()
    abstracts = json.loads((ROOT / "data/abstracts.json").read_text(encoding="utf-8"))
    validate(papers, abstracts)
    shown = {p["arxiv"]: plain_text(abstracts[p["arxiv"]]) for p in papers if p["arxiv"]}
    outputs = {
        "README.md": build_readme(papers), "catalog.md": build_catalog(papers), "popular.md": build_popular(papers), "README_zh.md": build_readme_zh(papers),
        "index.html": build_index(papers), "guide.html": build_guide(),
        "assets/overview.svg": overview(), "assets/overview-mobile.svg": mobile_overview(),
        # A script rather than JSON, because browsers block fetch() for pages opened from disk.
        "assets/abstracts.js": "window.LIBRARY_ABSTRACTS = " + json.dumps(shown, ensure_ascii=False, indent=0, sort_keys=True) + ";\n",
        "data/library.json": json.dumps(papers, ensure_ascii=False, indent=2) + "\n",
        "data/papers.bib": build_bibtex(papers),
        "feed.xml": build_feed(papers), "sitemap.xml": build_sitemap(),
        ".nojekyll": "",
    }
    for path, content in outputs.items():
        content = ("\n".join(line.rstrip() for line in content.splitlines()).rstrip() + "\n") if content else ""
        if path != "README_zh.md" and CJK.search(content):
            raise ValueError("Non-English output: " + path)
        (ROOT / path).write_text(content, encoding="utf-8")
    print(f'Built {CONFIG["repo"]}: {len(papers)} references, {len(CONFIG["topics"])} topics.')


if __name__ == "__main__":
    main()

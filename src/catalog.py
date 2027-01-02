"""Maintain the paper catalog. Uses only the Python standard library.

data/papers.csv is the single source of truth. Titles, authors, dates, and abstracts come from
the arXiv API; categories, venues, code links, and notes are curated by hand.

    python3 src/catalog.py add 2502.05171 --category "Scaled Pretraining" --code https://...
    python3 src/catalog.py refresh          # update titles, authors, and abstracts from arXiv
    python3 src/catalog.py discover --days 14   # list recent papers that nobody has reviewed
    python3 src/catalog.py skip 2612.00001 --reason "Agent loops"   # stop discover from listing a paper
    python3 src/catalog.py links            # find code and project links that no longer resolve
    python3 src/catalog.py citations        # update citation counts from Semantic Scholar

Run `python3 src/generator.py` after any change to the catalog.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data/papers.csv"
ABSTRACTS_PATH = ROOT / "data/abstracts.json"
SKIPPED_PATH = ROOT / "data/skipped.csv"
CITATIONS_PATH = ROOT / "data/citations.json"
FIELDS = ["category", "title", "publisher", "year", "type", "link", "authors", "code",
          "arxiv", "published", "note", "added"]
SKIPPED_FIELDS = ["arxiv", "title", "reason"]
API = "https://export.arxiv.org/api/query?"
SCHOLAR = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount,references.externalIds"
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = "{http://arxiv.org/schemas/atom}"
ARXIV_ID = re.compile(r"\d{4}\.\d{4,5}")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; catalog-maintenance/1.0)"}

# Exact phrases keep discovery precise. "Loop" alone mostly matches closed-loop control and agents.
PHRASES = [
    "looped transformer", "looped transformers", "looped language model", "looped language models",
    "looped diffusion", "looped mixture-of-experts", "looped MoE", "recurrent-depth",
    "depth-recurrent", "universal transformer", "universal transformers", "recursive transformer",
    "recursive transformers", "tiny recursive model", "tiny recursive models",
    "hierarchical reasoning model", "mixture-of-recursions",
]
ACCEPTED = re.compile(r"accept|publish|camera|to appear|spotlight|\boral\b|"
                      r"\b(?:NeurIPS|ICLR|ICML|ACL|EMNLP|NAACL|CVPR|ICCV|ECCV|AAAI|COLM|AISTATS|TMLR)\b", re.I)
PENDING = re.compile(r"submitted|under review|in submission", re.I)


def load_rows(path=CSV_PATH):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def save_rows(rows, path=CSV_PATH, fields=FIELDS):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        writer.writerows(rows)


def load_abstracts(path=ABSTRACTS_PATH):
    return json.loads(path.read_text(encoding="utf-8"))


def save_abstracts(abstracts, path=ABSTRACTS_PATH):
    text = json.dumps(dict(sorted(abstracts.items())), ensure_ascii=False, indent=0)
    path.write_text(text + "\n", encoding="utf-8")


def topics():
    config = json.loads((ROOT / "data/site.json").read_text(encoding="utf-8"))
    return [topic["name"] for topic in config["topics"]]


def parse_feed(xml):
    """Return arXiv metadata keyed by version-free ID."""
    papers = {}
    for entry in ET.fromstring(xml).findall(ATOM + "entry"):
        published = entry.find(ATOM + "published")
        if published is None:  # The API reports a bad ID as an entry without dates.
            continue
        comment = entry.find(ARXIV + "comment")
        key = re.sub(r"v\d+$", "", entry.find(ATOM + "id").text.split("/abs/")[-1])
        papers[key] = {
            "title": " ".join(entry.find(ATOM + "title").text.split()),
            "authors": ", ".join(a.find(ATOM + "name").text for a in entry.findall(ATOM + "author")),
            "published": published.text[:10],
            "abstract": " ".join(entry.find(ATOM + "summary").text.split()),
            "comment": " ".join((comment.text or "").split()) if comment is not None else "",
        }
    return papers


def query(params, attempts=4):
    request = urllib.request.Request(API + urllib.parse.urlencode(params), headers=HEADERS)
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return parse_feed(response.read())
        except (OSError, ET.ParseError):
            if attempt == attempts - 1:
                raise
            time.sleep(3 * (attempt + 1))


def fetch(ids, batch=100):
    papers = {}
    for start in range(0, len(ids), batch):
        if start:
            time.sleep(3)  # arXiv asks clients to wait three seconds between requests.
        chunk = ids[start:start + batch]
        papers.update(query({"id_list": ",".join(chunk), "max_results": len(chunk)}))
    return papers


def venue_hint(comment):
    """Return the arXiv comment when it suggests acceptance rather than submission."""
    return comment if ACCEPTED.search(comment) and not PENDING.search(comment) else ""


def make_row(arxiv_id, meta, categories, venue="arXiv", year=None, code="", note="", added=None):
    return {
        "category": ";".join(categories), "title": meta["title"], "publisher": venue,
        "year": str(year or meta["published"][:4]), "type": "paper",
        "link": "https://arxiv.org/abs/" + arxiv_id, "authors": meta["authors"], "code": code,
        "arxiv": arxiv_id, "published": meta["published"], "note": note,
        "added": added or date.today().isoformat(),
    }


def new_paper(arxiv_id):
    """Fetch a paper that is in neither the catalog nor the skipped list."""
    if any(row["arxiv"] == arxiv_id for row in load_rows()):
        sys.exit(arxiv_id + " is already in the catalog.")
    for row in load_rows(SKIPPED_PATH):
        if row["arxiv"] == arxiv_id:
            sys.exit(f'{arxiv_id} was skipped: {row["reason"]}\n'
                     "To reconsider it, remove its row from data/skipped.csv first.")
    meta = fetch([arxiv_id]).get(arxiv_id)
    return meta or sys.exit("arXiv returned no metadata for " + arxiv_id)


def command_add(args):
    known = topics()
    unknown = [name for name in args.category if name not in known]
    if unknown:
        sys.exit("Unknown category: " + ", ".join(unknown) + "\nChoose from:\n  " + "\n  ".join(known))
    meta = new_paper(args.arxiv)
    rows = load_rows()
    rows.append(make_row(args.arxiv, meta, args.category, args.venue, args.year, args.code, args.note))
    abstracts = load_abstracts()
    abstracts[args.arxiv] = meta["abstract"]
    save_rows(rows)
    save_abstracts(abstracts)
    print("Added: " + meta["title"])
    if args.venue == "arXiv" and venue_hint(meta["comment"]):
        print("The arXiv comment may name a venue: " + meta["comment"])
    print("Next: python3 src/generator.py")


def command_skip(args):
    meta = new_paper(args.arxiv)
    rows = load_rows(SKIPPED_PATH)
    rows.append({"arxiv": args.arxiv, "title": meta["title"], "reason": args.reason})
    save_rows(sorted(rows, key=lambda row: row["arxiv"]), SKIPPED_PATH, SKIPPED_FIELDS)
    print("Skipped: " + meta["title"])


def apply_refresh(rows, abstracts, papers):
    """Update rows and abstracts in place. Return change and venue messages."""
    changes, venues = [], []
    for row in rows:
        meta = papers.get(row["arxiv"])
        if not meta:
            if row["arxiv"]:
                changes.append(row["arxiv"] + ": no metadata returned; left unchanged")
            continue
        for field in ("title", "authors"):
            if row[field] != meta[field]:
                changes.append(f'{row["arxiv"]}: {field}: {row[field][:90]} -> {meta[field][:90]}')
                row[field] = meta[field]
        abstracts[row["arxiv"]] = meta["abstract"]
        if row["publisher"] == "arXiv" and venue_hint(meta["comment"]):
            venues.append(f'{row["arxiv"]}: {meta["comment"][:160]}')
    return changes, venues


def command_refresh(args):
    rows, abstracts = load_rows(), load_abstracts()
    papers = fetch([row["arxiv"] for row in rows if row["arxiv"]])
    changes, venues = apply_refresh(rows, abstracts, papers)
    print("\n".join(changes) or "Titles and authors are current.")
    if venues:
        print("\nCheck these arXiv comments and update the venue by hand if appropriate:")
        print("\n".join(venues))
    if not args.dry_run:
        save_rows(rows)
        save_abstracts(abstracts)


def markdown_candidate(arxiv_id, meta):
    title = re.sub(r"([\[\]<>`*_])", r"\\\1", meta["title"]).replace("@", "@\u200b")
    return f'- [ ] [{title}](https://arxiv.org/abs/{arxiv_id}) ({meta["published"]}, `{arxiv_id}`)'


def command_discover(args):
    since = date.today() - timedelta(days=args.days)
    window = f'submittedDate:[{since:%Y%m%d}0000 TO {date.today():%Y%m%d}2359]'
    phrases = " OR ".join(f'abs:"{phrase}"' for phrase in PHRASES)
    known = {row["arxiv"] for row in load_rows() + load_rows(SKIPPED_PATH)}
    found, start, size = {}, 0, 200
    while True:
        page = query({"search_query": f"({phrases}) AND {window}", "start": start,
                      "max_results": size, "sortBy": "submittedDate", "sortOrder": "descending"})
        found.update(page)
        if len(page) < size:
            break
        start += size
        time.sleep(3)
    fresh = {key: meta for key, meta in found.items() if key not in known}
    for key in sorted(fresh, key=lambda k: (fresh[k]["published"], k), reverse=True):
        print(markdown_candidate(key, fresh[key]))
    print(f"{len(found)} matches since {since}; {len(fresh)} not yet reviewed.", file=sys.stderr)


def link_status(url):
    method = "HEAD"
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers=HEADERS, method=method)
            with urllib.request.urlopen(request, timeout=20) as response:
                return response.status
        except urllib.error.HTTPError as error:
            if method == "HEAD" and error.code != 429:
                method = "GET"  # Some servers reject HEAD, so confirm every error with GET.
                continue
            if error.code != 429 and error.code < 500:
                return error.code
        except OSError:
            pass
        time.sleep(2 * (attempt + 1))
    return 0


def command_links(args):
    urls = {}
    for row in load_rows():
        for url in (row["code"], "" if row["arxiv"] else row["link"]):
            if url:
                urls.setdefault(url, row["title"])
    for title, url in re.findall(r"\*\*\[([^\]]+)\]\((https://(?:[^()]|\([^()]*\))+)\)", (ROOT / "blogs.md").read_text(encoding="utf-8")):
        urls.setdefault(url, title)
    with ThreadPoolExecutor(16) as pool:
        statuses = dict(zip(urls, pool.map(link_status, urls)))
    dead = [url for url, status in statuses.items() if status in (404, 410)]
    unclear = [url for url, status in statuses.items() if status not in (404, 410) and not 200 <= status < 400]
    for url in dead:
        print(f"- [ ] {url} ({statuses[url]}): {urls[url]}")
    for url in unclear:
        print(f"Could not verify {url} (status {statuses[url] or 'unreachable'})", file=sys.stderr)
    print(f"{len(urls)} links checked; {len(dead)} missing, {len(unclear)} unverified.", file=sys.stderr)


def fetch_citations(ids, catalog_ids):
    """Return the total citation count of each paper, and which catalog papers it cites."""
    body = json.dumps({"ids": ["ARXIV:" + i for i in ids]}).encode()
    request = urllib.request.Request(SCHOLAR, body, {**HEADERS, "Content-Type": "application/json"})
    for attempt in range(40):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                results = json.load(response)
            break
        except urllib.error.HTTPError as error:
            if error.code != 429 and error.code < 500:
                raise
        except OSError:
            pass
        time.sleep(min(30, 5 * (attempt + 1)))  # Anonymous requests share one rate limit.
    else:
        sys.exit("Semantic Scholar did not respond. Run the command again later.")
    found = {}
    for paper_id, result in zip(ids, results):
        if result:
            references = result.get("references") or []
            cited = {(ref.get("externalIds") or {}).get("ArXiv") for ref in references}
            found[paper_id] = {"total": result["citationCount"], "has_references": bool(references),
                               "cites": sorted((cited & catalog_ids) - {paper_id})}
    return found


def save_citations(papers, day, path=CITATIONS_PATH):
    lines = ",\n".join(f"{json.dumps(key)}: {json.dumps(papers[key])}" for key in sorted(papers))
    path.write_text(f'{{"source": "Semantic Scholar", "date": "{day}", "papers": {{\n{lines}\n}}}}\n', encoding="utf-8")


def command_citations(args):
    ids = [row["arxiv"] for row in load_rows() if row["arxiv"]]
    papers = {}
    for start in range(0, len(ids), 80):
        papers.update(fetch_citations(ids[start:start + 80], set(ids)))
        print(f"{min(start + 80, len(ids))} of {len(ids)} papers", file=sys.stderr)
        time.sleep(2)
    save_citations(papers, date.today().isoformat())
    print(f"Saved counts for {len(papers)} papers. Next: python3 src/generator.py")


def arxiv_id(text):
    if not ARXIV_ID.fullmatch(text):
        raise argparse.ArgumentTypeError("expected a version-free arXiv ID such as 2502.05171; "
                                         "add papers hosted elsewhere directly to data/papers.csv")
    return text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="add an arXiv paper")
    add.add_argument("arxiv", type=arxiv_id, help="version-free arXiv ID")
    add.add_argument("--category", action="append", required=True, help="repeat for secondary topics; put the primary topic first")
    add.add_argument("--venue", default="arXiv")
    add.add_argument("--year", type=int, help="venue year; defaults to the first-preprint year")
    add.add_argument("--code", default="")
    add.add_argument("--note", default="", help="one factual sentence about the method")
    add.set_defaults(run=command_add)
    skip = commands.add_parser("skip", help="record a paper that does not belong in the catalog")
    skip.add_argument("arxiv", type=arxiv_id, help="version-free arXiv ID")
    skip.add_argument("--reason", required=True, help="one short phrase")
    skip.set_defaults(run=command_skip)
    refresh = commands.add_parser("refresh", help="update titles, authors, and abstracts")
    refresh.add_argument("--dry-run", action="store_true")
    refresh.set_defaults(run=command_refresh)
    discover = commands.add_parser("discover", help="list recent papers that nobody has reviewed")
    discover.add_argument("--days", type=int, default=14)
    discover.set_defaults(run=command_discover)
    links = commands.add_parser("links", help="report links that return 404 or 410")
    links.set_defaults(run=command_links)
    citations = commands.add_parser("citations", help="update citation counts from Semantic Scholar; takes several minutes")
    citations.set_defaults(run=command_citations)
    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()

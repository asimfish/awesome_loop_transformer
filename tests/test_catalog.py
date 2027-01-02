"""Unit tests for the catalog tools and generator. Run: python3 -m unittest discover tests"""
from pathlib import Path
import contextlib
import copy
import io
import json
import re
import runpy
import sys
import tempfile
import unittest
import urllib.error
import xml.etree.ElementTree as ET
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import catalog  # noqa: E402

SITE = runpy.run_path(str(ROOT / "scripts/build_site.py"))
FEED = b"""<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
<entry><id>http://arxiv.org/abs/2612.00001v3</id><published>2026-12-01T00:00:00Z</published>
<title>A Looped
  Title</title><summary> An  abstract. </summary><author><name>Ada One</name></author>
<author><name>Bo Two</name></author><arxiv:comment>Accepted at ICLR 2027</arxiv:comment></entry>
<entry><id>http://arxiv.org/api/errors</id><title>Error</title><summary>bad id</summary></entry></feed>"""


class FeedTests(unittest.TestCase):
    def test_parse_strips_version_and_whitespace(self):
        papers = catalog.parse_feed(FEED)
        self.assertEqual(list(papers), ["2612.00001"])
        self.assertEqual(papers["2612.00001"], {
            "title": "A Looped Title", "authors": "Ada One, Bo Two", "published": "2026-12-01",
            "abstract": "An abstract.", "comment": "Accepted at ICLR 2027"})

    def test_venue_hint_ignores_submissions(self):
        self.assertTrue(catalog.venue_hint("Accepted at NeurIPS 2026"))
        self.assertFalse(catalog.venue_hint("Submitted to AAAI-27"))
        self.assertFalse(catalog.venue_hint("Under review at ICLR 2027"))
        self.assertFalse(catalog.venue_hint("12 pages, 3 figures"))


class CatalogTests(unittest.TestCase):
    def test_csv_round_trip_is_lossless(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "papers.csv"
            catalog.save_rows(catalog.load_rows(), path)
            self.assertEqual(path.read_bytes(), catalog.CSV_PATH.read_bytes())

    def test_refresh_keeps_curated_fields(self):
        meta = catalog.parse_feed(FEED)
        row = catalog.make_row("2612.00001", meta["2612.00001"], ["Surveys"], code="https://github.com/a/b", added="2026-12-02")
        row["title"], abstracts = "Old title", {}
        changes, venues = catalog.apply_refresh([row], abstracts, meta)
        self.assertEqual(row["title"], "A Looped Title")
        self.assertEqual((row["code"], row["category"], row["added"]), ("https://github.com/a/b", "Surveys", "2026-12-02"))
        self.assertEqual(abstracts, {"2612.00001": "An abstract."})
        self.assertEqual((len(changes), len(venues)), (1, 1))

    def test_refresh_leaves_rows_without_metadata(self):
        row = {"arxiv": "2612.99999", "title": "Kept", "authors": "A", "publisher": "arXiv"}
        changes, _ = catalog.apply_refresh([row], {}, {})
        self.assertEqual(row["title"], "Kept")
        self.assertIn("no metadata", changes[0])

    def test_candidates_cannot_mention_users_or_break_links(self):
        line = catalog.markdown_candidate("2612.00001", {"title": "Ask @someone [now]", "published": "2026-12-01"})
        self.assertNotIn("@someone", line)
        self.assertIn(r"\[now\]", line)

    def test_add_rejects_unknown_category_before_any_request(self):
        with mock.patch.object(catalog, "query", side_effect=AssertionError("network used")):
            with self.assertRaises(SystemExit) as caught:
                catalog.main(["add", "2612.00001", "--category", "Nonsense"])
        self.assertIn("Unknown category", str(caught.exception))

    def test_skipped_papers_are_not_reported_or_added(self):
        meta = catalog.parse_feed(FEED)
        with tempfile.TemporaryDirectory() as folder:
            skipped = Path(folder) / "skipped.csv"
            catalog.save_rows([], skipped, catalog.SKIPPED_FIELDS)
            with mock.patch.object(catalog, "SKIPPED_PATH", skipped), mock.patch.object(catalog, "query", return_value=meta):
                def run(*args):
                    out = io.StringIO()
                    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                        catalog.main(args)
                    return out.getvalue()

                self.assertIn("2612.00001", run("discover"))
                run("skip", "2612.00001", "--reason", "Agent loops")
                self.assertEqual(run("discover"), "")
                with self.assertRaises(SystemExit) as caught:
                    run("add", "2612.00001", "--category", "Surveys")
                self.assertIn("Agent loops", str(caught.exception))

    def test_skipped_list_does_not_overlap_the_catalog(self):
        skipped = catalog.load_rows(catalog.SKIPPED_PATH)
        ids = [row["arxiv"] for row in skipped]
        self.assertEqual(len(set(ids)), len(ids))
        self.assertEqual(set(ids) & {row["arxiv"] for row in catalog.load_rows()}, set())
        self.assertTrue(all(row["reason"] for row in skipped))

    def test_link_errors_are_confirmed_with_get(self):
        def fake_open(request, timeout):
            calls.append(request.get_method())
            if request.get_method() == "HEAD" or gone:
                raise urllib.error.HTTPError(request.full_url, 404, "", {}, None)
            return contextlib.nullcontext(mock.Mock(status=200))

        for gone, expected in ((False, 200), (True, 404)):
            calls = []
            with self.subTest(gone=gone), mock.patch.object(catalog.urllib.request, "urlopen", fake_open):
                self.assertEqual(catalog.link_status("https://x/page"), expected)
                self.assertEqual(calls, ["HEAD", "GET"])

    def test_links_reports_only_missing_pages(self):
        rows = [{"code": "https://x/404", "link": "", "arxiv": "1", "title": "Gone"},
                {"code": "https://x/500", "link": "", "arxiv": "2", "title": "Flaky"}]
        out = io.StringIO()
        with mock.patch.object(catalog, "load_rows", return_value=rows), \
                mock.patch.object(catalog, "link_status", side_effect=lambda url: 404 if url.endswith("404") else 0), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            catalog.main(["links"])
        self.assertIn("Gone", out.getvalue())
        self.assertNotIn("Flaky", out.getvalue())


class GeneratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.papers = SITE["load_papers"]()
        cls.abstracts = json.loads((ROOT / "data/abstracts.json").read_text(encoding="utf-8"))

    def assertInvalid(self, message, **changes):
        papers = copy.deepcopy(self.papers)
        papers[-1].update(changes)
        with self.assertRaisesRegex(ValueError, message):
            SITE["validate"](papers, self.abstracts)

    def test_current_catalog_is_valid(self):
        SITE["validate"](self.papers, self.abstracts)

    def test_validation_catches_common_mistakes(self):
        first = self.papers[0]
        self.assertInvalid("Duplicate paper ID", id=first["id"])
        self.assertInvalid("Duplicate title", title=first["title"].upper())
        self.assertInvalid("Missing authors", authors="")
        self.assertInvalid("Year precedes", year=1900)
        self.assertInvalid("collection snapshot", added="2999-01-01")
        paper = self.papers[-1]["links"][0]
        self.assertInvalid("https", links=[paper, {"label": "Code", "url": "http://example.com"}])
        self.assertInvalid("this repository", links=[paper, {"label": "Code", "url": SITE["REPO_URL"]}])

    def test_paper_list_has_every_paper_once(self):
        topics = SITE["build_catalog"](self.papers).split('<a id="', 1)[1]
        entries = [line for line in topics.splitlines() if line.startswith("- ")]
        self.assertEqual(len(entries), len(self.papers))
        for paper in self.papers:
            self.assertEqual(sum(f']({paper["links"][0]["url"]}) (' in line for line in entries), 1, paper["title"])

    def test_starting_points_belong_to_their_topic(self):
        tags = {p["id"].removeprefix("loop-"): p["tags"] for p in self.papers}
        for topic in SITE["CONFIG"]["topics"]:
            for _, key in topic["start"]:
                self.assertIn(topic["name"], tags[key], key)

    def test_guide_code_matches_the_example(self):
        def code(text):
            return [line.strip() for line in text.splitlines() if line.strip()]
        guide = (ROOT / "guide.md").read_text(encoding="utf-8")
        example = code((ROOT / "examples/tiny_loop.py").read_text(encoding="utf-8"))
        snippet = code(re.search(r"```python\n(.*?)```", guide, re.S)[1])
        start = example.index(snippet[0], example.index("class Transformer(nn.Module):"))
        self.assertEqual(example[start:start + len(snippet)], snippet)

    def test_markdown_rendering(self):
        render = SITE["render_markdown"]
        self.assertEqual(render("Use **two** `a<b>` [notes](models.md)."),
                         f'<p>Use <strong>two</strong> <code>a&lt;b&gt;</code> <a href="{SITE["REPO_URL"]}/blob/main/models.md">notes</a>.</p>')
        self.assertIn(f'{SITE["REPO_URL"]}/blob/main/examples/tiny_loop.py', render("[code](examples/tiny_loop.py)"))
        self.assertEqual(render("- a\n- b"), "<ul><li>a</li><li>b</li></ul>")
        # A URL may hold one balanced pair of parentheses, as Wikipedia URLs do.
        self.assertEqual(render("See [Loop](https://en.wikipedia.org/wiki/Loop_(computing))."),
                         '<p>See <a href="https://en.wikipedia.org/wiki/Loop_(computing)">Loop</a>.</p>')
        self.assertEqual(render("[empty]()"), "<p>[empty]()</p>")
        self.assertIn("<td>2</td>", render("| a | b |\n| --- | --- |\n| 1 | 2 |"))
        self.assertIn("**not bold**", render("```\n**not bold**\n```"))

    def test_titles_escape_markdown(self):
        paper = {"title": "A [b] | *c*", "links": [{"label": "Paper", "url": "https://x"}]}
        self.assertEqual(SITE["title_link"](paper), r"[A \[b\] \| \*c\*](https://x)")

    def test_feed_lists_recent_papers_newest_first(self):
        ns = {"a": "http://www.w3.org/2005/Atom"}
        feed = ET.fromstring(SITE["build_feed"](self.papers).encode())
        dates = [e.findtext("a:published", namespaces=ns) for e in feed.findall("a:entry", ns)]
        ids = [e.findtext("a:id", namespaces=ns) for e in feed.findall("a:entry", ns)]
        self.assertEqual(len(ids), 50)
        self.assertEqual(len(set(ids)), 50)
        self.assertEqual(dates, sorted(dates, reverse=True))
        self.assertEqual(dates[0][:10], max(p["published"] for p in self.papers))

    def test_evidence_papers_are_in_the_catalog(self):
        cited = set(re.findall(r"arxiv\.org/abs/([\d.]+)", (ROOT / "evidence.md").read_text(encoding="utf-8")))
        self.assertGreater(len(cited), 15)
        self.assertEqual(cited - {p["arxiv"] for p in self.papers}, set())

    def test_citation_data_matches_the_catalog(self):
        data = json.loads(catalog.CITATIONS_PATH.read_text(encoding="utf-8"))
        ids = {p["arxiv"] for p in self.papers if p["arxiv"]}
        self.assertLessEqual(data["date"], SITE["CONFIG"]["snapshot"])
        self.assertGreater(len(data["papers"]) / len(ids), 0.95)
        for key, info in data["papers"].items():
            self.assertIn(key, ids)
            self.assertLessEqual(set(info["cites"]), ids - {key})

    def test_rankings_follow_their_rules(self):
        popular, counted = SITE["popular"], SITE["COUNTED"].isoformat()
        for p in self.papers:
            self.assertLessEqual(p["cited_recently"], p["cited_here"])
        for days, key in ((None, "cited_here"), (365, "cited_recently"), (90, "cited_here")):
            group = popular(self.papers, days, key)
            self.assertEqual([p[key] for p in group], sorted((p[key] for p in group), reverse=True))
            self.assertEqual(len(group), 10)
            if days:
                self.assertTrue(all((SITE["date"].fromisoformat(counted) - SITE["date"].fromisoformat(p["published"])).days <= days for p in group))

    def test_citations_count_only_catalog_papers(self):
        reply = json.dumps([{"citationCount": 9, "references": [{"externalIds": {"ArXiv": "1"}}, {"externalIds": {"ArXiv": "2"}},
                                                               {"externalIds": {"ArXiv": "77"}}, {"externalIds": None}]}, None]).encode()
        with mock.patch.object(catalog.urllib.request, "urlopen", return_value=contextlib.nullcontext(io.BytesIO(reply))):
            found = catalog.fetch_citations(["1", "2"], {"1", "2", "3"})
        self.assertEqual(found, {"1": {"total": 9, "has_references": True, "cites": ["2"]}})

    def test_bibtex_keys_are_unique(self):
        keys = [line for line in SITE["build_bibtex"](self.papers).splitlines() if line.startswith("@misc{")]
        self.assertEqual(len(keys), len(self.papers))
        self.assertEqual(len(set(keys)), len(keys))

    def test_plain_text(self):
        for source, expected in [(r"$1.9\times$ faster", "1.9× faster"), ("LoopT$^3$", "LoopT³"), (r"Loop-$μ$P", "Loop-μP"),
                                 (r"\textbf{LoopX} gains $+3\%$", "LoopX gains +3%"), (r"$\le 2$-hop", "≤ 2-hop")]:
            self.assertEqual(SITE["plain_text"](source), expected)


if __name__ == "__main__":
    unittest.main()

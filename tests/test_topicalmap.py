import contextlib
import copy
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from topicalmap import cli, model, render, reports, rules  # noqa: E402


def node(node_id, query, **extra):
    base = {
        "id": node_id, "title": node_id.title(), "type": "cluster", "section": "core",
        "parent": None, "owner_query": query, "intent": "commercial", "decision": "create",
        "unique_input": "own photos", "questions": ["How much?"], "links_to": [],
    }
    base.update(extra)
    return base


def link(to):
    return {"to": to, "reason": "next step"}


def good():
    return {
        "spec_version": "1.0",
        "map": {
            "name": "Test", "source_context": "sells bikes", "central_entity": "bicycle",
            "audience": "riders", "language": "en", "market": "US",
            "out_of_scope": [{"topic": "motorcycles", "reason": "not sold"}],
        },
        "nodes": [
            node("bikes", "buy bicycle", links_to=[link("repair")]),
            node("repair", "bike repair near me", section="outer", parent="bikes",
                 query_network=["fix my bike"], links_to=[link("bikes")]),
            node("rust", "remove rust from chain", decision="section", target="repair", reason="short answer"),
        ],
    }


def found(data, **kw):
    return {rule for _, rule, _, _ in rules.validate(data, **kw)}


class Rules(unittest.TestCase):
    """Each rule has one map that passes (good) and one that fails."""

    def fails(self, rule, change, **kw):
        data = good()
        change(data["nodes"], data["map"])
        self.assertNotIn(rule, found(good(), **kw))
        self.assertIn(rule, found(data, **kw))

    def test_good_map_is_clean(self):
        self.assertEqual(rules.validate(good()), [])

    def test_tm00_structure(self):
        self.fails("TM00", lambda n, m: n[0].update(type="hub"))
        self.fails("TM00", lambda n, m: n[0].update(colour="red"))
        self.fails("TM00", lambda n, m: n[1].update(id="bikes"))
        self.fails("TM00", lambda n, m: n[0].update(priority=True))
        self.fails("TM00", lambda n, m: n[0].update(links_to=[{"to": "repair"}]))
        self.fails("TM00", lambda n, m: m.update(audience=" "))
        self.fails("TM00", lambda n, m: n[0].update(title=""))

    def test_tm00_survives_wrong_types(self):
        for broken in ({}, {"map": 1, "nodes": 2}, {"map": {}, "nodes": [1, {}]}, {"nodes": [{"id": 3, "type": []}]}):
            self.assertIn("TM00", found(broken))

    def test_tm01_ignores_case_and_accents(self):
        self.fails("TM01", lambda n, m: n[1].update(owner_query="Buy  BICYCLÉ"))

    def test_tm02_parent(self):
        self.fails("TM02", lambda n, m: n[1].update(parent="nowhere"))
        self.fails("TM02", lambda n, m: n[0].update(parent="repair"))
        self.fails("TM02", lambda n, m: n[1].update(parent="rust"))

    def test_tm03_numbers(self):
        metric = {"name": "volume", "value": 90, "source": "tool", "date": "2026-12-22", "origin": "measured"}
        data = good()
        data["nodes"][0]["metrics"] = [metric]
        self.assertEqual(found(data), set())
        for field in metric:
            self.fails("TM03", lambda n, m: n[0].update(metrics=[{k: v for k, v in metric.items() if k != field}]))

    def test_tm04_decisions(self):
        self.fails("TM04", lambda n, m: n[2].update(reason=""))
        self.fails("TM04", lambda n, m: n[2].update(target=None))
        self.fails("TM04", lambda n, m: n[2].update(target="nowhere"))
        self.fails("TM04", lambda n, m: n[2].update(target="rust"))

    def test_tm05_links(self):
        for to in ("nowhere", "rust", "bikes"):
            self.fails("TM05", lambda n, m: n[0]["links_to"].append(link(to)))

    def test_tm06_orphan(self):
        self.fails("TM06", lambda n, m: n[0].update(links_to=[]))

    def test_tm07_outer_without_path(self):
        self.fails("TM07", lambda n, m: n[1].update(links_to=[]))

    def test_tm07_accepts_an_indirect_path(self):
        data = good()
        data["nodes"].append(node("parts", "bike parts list", section="outer", links_to=[link("repair")]))
        self.assertNotIn("TM07", found(data))

    def test_tm08_unique_input(self):
        self.fails("TM08", lambda n, m: n[0].update(unique_input=" "))

    def test_tm09_variations(self):
        def change(n, m):
            n.append(node("bikes-2", "buy a bicycle online"))
        data = good()
        change(data["nodes"], None)
        self.assertIn("TM09", found(data, threshold=0.6))
        self.assertNotIn("TM09", found(data, threshold=0.9))

    def test_tm10_scope(self):
        self.fails("TM10", lambda n, m: m.update(out_of_scope=[]))

    def test_tm11_shared_query(self):
        self.fails("TM11", lambda n, m: n[0].update(query_network=["Fix my bike"]))

    def test_tm12_questions(self):
        self.fails("TM12", lambda n, m: n[0].update(questions=[]))

    def test_non_latin_queries_are_not_empty(self):
        self.assertEqual(model.normalize("自転車 修理"), "自転車 修理")
        self.assertEqual(rules.similarity("ремонт", "велосипед"), 0)


class Files(unittest.TestCase):
    def test_csv_round_trip(self):
        data = good()
        data["nodes"][0]["metrics"] = [
            {"name": "volume", "value": 90, "source": "a, b", "date": "2026-12-22", "origin": "measured"}]
        data["nodes"][0]["priority"] = 2
        data["nodes"][1]["url"] = "https://example.com/repair/"
        back = model.from_csv(model.to_csv(data), data["map"])
        self.assertEqual(reports.diff(data, back), {"added": [], "removed": [], "changed": {}})
        self.assertEqual(found(back), set())

    def test_csv_with_semicolons(self):
        text = "id;title;type;section;owner_query;intent;decision\na;A;pillar;core;q, with comma;commercial;keep\n"
        self.assertEqual(model.from_csv(text)["nodes"][0]["owner_query"], "q, with comma")

    def test_csv_errors_are_clear(self):
        for text in ("", "id,title\na,b\n", "id,title,type,section,owner_query,intent,decision,foo\n"):
            with self.assertRaises(model.MapError):
                model.from_csv(text)

    def test_blank_map_is_valid(self):
        self.assertEqual(rules.validate(model.blank()), [])


class Render(unittest.TestCase):
    def test_html_escapes_content(self):
        data = good()
        data["nodes"][0]["title"] = "<script>alert(1)</script>"
        page = render.html(data)
        self.assertNotIn("<script>alert", page)
        self.assertNotIn("http://", page)

    def test_mermaid_escapes_quotes(self):
        data = good()
        data["nodes"][0]["title"] = 'The "best" bike'
        self.assertIn("The &quot;best&quot; bike", render.mermaid(data))

    def test_every_node_appears_once_even_in_a_cycle(self):
        data = good()
        data["nodes"][0]["parent"] = "repair"
        self.assertEqual(sorted(n["id"] for _, n in render.walk(data)), ["bikes", "repair", "rust"])


class Docs(unittest.TestCase):
    """Relative links, anchors and evidence codes of every Markdown file."""

    @staticmethod
    def slugs(text):
        found = set()
        for title in re.findall(r"(?m)^#{1,6} (.+)$", re.sub(r"(?s)```.*?```", "", text)):
            title = re.sub(r"[^\w\- ]", "", title.strip().lower())
            found.add(title.replace(" ", "-"))
        return found

    def test_links(self):
        texts = {}
        for folder, names, files in os.walk(ROOT):
            names[:] = [n for n in names if not n.startswith(".") or n == ".github"]
            for name in files:
                if name.endswith(".md"):
                    path = os.path.join(folder, name)
                    with open(path, encoding="utf-8") as handle:
                        texts[os.path.normpath(path)] = handle.read()
        self.assertGreater(len(texts), 20)
        problems = []
        for path, text in texts.items():
            body = re.sub(r"(?s)```.*?```", "", text)
            for link in re.findall(r"\]\(([^)\s]+)\)", body):
                if re.match(r"[a-z]+:", link):
                    continue
                target, _, anchor = link.partition("#")
                goal = os.path.normpath(os.path.join(os.path.dirname(path), target)) if target else path
                if not os.path.exists(goal):
                    problems.append("%s: %s does not exist" % (os.path.relpath(path, ROOT), link))
                elif anchor and goal in texts and anchor not in self.slugs(texts[goal]):
                    problems.append("%s: %s has no such heading" % (os.path.relpath(path, ROOT), link))
            for label, anchor in re.findall(r"\[(EV-\d+)\]\([^)]*#(ev-\d+)\)", body):
                if label.lower() != anchor:
                    problems.append("%s: %s points to %s" % (os.path.relpath(path, ROOT), label, anchor))
        self.assertEqual(problems, [])


class Coverage(unittest.TestCase):
    def test_numbers(self):
        for text, value in (("310", 310), ("310.0", 310), ("9,5", 9), ("1,234", 1234),
                            ("1.234", 1234), ("1 234 567", 1234567), ("", 0), (None, 0)):
            self.assertEqual(reports._whole(text), value, text)

    def test_same_url(self):
        same = reports._same_url
        self.assertTrue(same("/", "https://www.example.com/"))
        self.assertTrue(same("/", "https://example.com"))
        self.assertTrue(same("/a/", "https://example.com/a"))
        self.assertTrue(same("http://example.com/a", "https://www.example.com/a/"))
        self.assertFalse(same("/", "https://example.com/a/"))
        self.assertFalse(same("https://example.com/a", "https://example.org/a"))

    def rows(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "gsc.csv")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return reports.read_gsc(path)

    def test_three_languages(self):
        for head in ("Top queries,Clicks,Impressions,CTR,Position",
                     "Principais consultas,Cliques,Impressões,CTR,Posição",
                     "Consultas principales,Clics,Impresiones,CTR,Posición"):
            self.assertEqual(self.rows(head + '\nbuy bicycle,3,"1,200",0.2%,4.1\n'),
                             [{"query": "buy bicycle", "page": "", "clicks": 3, "impressions": 1200}])

    def test_report(self):
        data = good()
        data["nodes"][0]["url"] = "/bikes/"
        rows = self.rows("Query,Page,Clicks,Impressions\n"
                         "buy bicycle,https://www.example.com/bikes/,1,50\n"
                         "Buy Bicycle,https://example.com/blog/,0,30\n"
                         "bike insurance,https://example.com/,0,40\nrare,https://example.com/,0,1\n")
        result = reports.coverage(data, rows)
        self.assertEqual(result["nodes_with_impressions"], [{"id": "bikes", "impressions": 80, "clicks": 1}])
        self.assertEqual(result["nodes_without_impressions"], ["repair"])
        self.assertEqual([q["query"] for q in result["queries_outside_the_map"]], ["bike insurance"])
        self.assertEqual([q["page"] for q in result["queries_on_another_url"]], ["https://example.com/blog/"])


class Command(unittest.TestCase):
    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_exit_codes_and_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            ok, bad = os.path.join(folder, "ok.json"), os.path.join(folder, "bad.json")
            broken = copy.deepcopy(good())
            broken["nodes"][0]["links_to"] = []
            for path, data in ((ok, good()), (bad, broken)):
                with open(path, "w", encoding="utf-8") as handle:
                    json.dump(data, handle)
            self.assertEqual(self.run_cli("validate", ok)[0], 0)
            self.assertEqual(self.run_cli("validate", bad)[0], 0)
            self.assertEqual(self.run_cli("validate", bad, "--strict")[0], 1)
            self.assertEqual(self.run_cli("validate", os.path.join(folder, "none.json"))[0], 2)
            self.assertEqual(self.run_cli("render", ok, "-o", bad)[0], 2)
            code, out, _ = self.run_cli("validate", bad, "--format", "github")
            self.assertTrue(out.startswith("::warning file="))
            self.assertEqual(json.loads(self.run_cli("validate", ok, "--format", "json")[1])[0]["errors"], 0)

    def test_runs_as_module(self):
        done = subprocess.run([sys.executable, "-m", "topicalmap", "rules"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0)
        self.assertEqual(len(done.stdout.splitlines()), len(rules.RULES))


class Examples(unittest.TestCase):
    def test_examples(self):
        folder = os.path.join(ROOT, "examples")
        names = [n for n in sorted(os.listdir(folder)) if os.path.isdir(os.path.join(folder, n))]
        self.assertTrue(names)
        for name in names:
            with self.subTest(name):
                got = found(model.load(os.path.join(folder, name, "map.json")))
                expected = set(rules.RULES) - {"TM00"} if name == "with-mistakes" else set()
                self.assertEqual(got, expected)


if __name__ == "__main__":
    unittest.main()

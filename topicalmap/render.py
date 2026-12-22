"""Mermaid diagram, Markdown outline and self-contained HTML page."""

from html import escape

from .model import is_page


def _children(nodes):
    """Children by parent id. Nodes with a missing parent go to the root."""
    ids = {n["id"] for n in nodes}
    tree = {}
    for node in nodes:
        parent = node.get("parent")
        tree.setdefault(parent if parent in ids else None, []).append(node)
    return tree


def walk(data):
    """Yield (depth, node) in tree order. Each node appears once, even in a cycle."""
    nodes = data["nodes"]
    tree, seen = _children(nodes), set()

    def visit(items, depth):
        for node in items:
            if node["id"] in seen:
                continue
            seen.add(node["id"])
            yield depth, node
            yield from visit(tree.get(node["id"], []), depth + 1)

    yield from visit(tree.get(None, []), 0)
    yield from visit(nodes, 0)


def mermaid(data, links=False):
    """Flowchart for GitHub. Dashed boxes are topics that did not become pages."""
    def text(value):
        value = value.replace("&", "&amp;").replace('"', "&quot;")
        return value.replace("<", "&lt;").replace(">", "&gt;").replace("\n", " ")

    # "end" and other words are reserved in Mermaid, so ids are positional.
    alias = {n["id"]: "n%d" % i for i, n in enumerate(data["nodes"], 1)}
    out = ["flowchart LR"]
    for node in data["nodes"]:
        out.append('  %s["%s"]:::%s' % (
            alias[node["id"]], text(node["title"]), node["section"] if is_page(node) else "out"))
    for node in data["nodes"]:
        if node.get("parent") in alias:
            out.append("  %s --> %s" % (alias[node["parent"]], alias[node["id"]]))
        if node.get("target") in alias:
            out.append("  %s -. %s .-> %s" % (alias[node["id"]], node["decision"], alias[node["target"]]))
        if links:
            for link in node.get("links_to") or []:
                if link["to"] in alias:
                    out.append("  %s -.-> %s" % (alias[node["id"]], alias[link["to"]]))
    out += [
        "  classDef core fill:#1f3a5f,stroke:#1f3a5f,color:#ffffff",
        "  classDef outer fill:#dbe7f5,stroke:#1f3a5f,color:#10233b",
        "  classDef out fill:#ffffff,stroke:#8a8a8a,color:#555555,stroke-dasharray:4 3",
    ]
    return "\n".join(out) + "\n"


def markdown(data):
    head = data["map"]
    out = ["# %s" % head["name"], ""]
    for label, key in (("Source context", "source_context"), ("Central entity", "central_entity"),
                       ("Audience", "audience"), ("Language", "language"), ("Market", "market")):
        out.append("- **%s:** %s" % (label, head[key]))
    out += ["", "## Pages and decisions", ""]
    for depth, node in walk(data):
        out.append("%s- **%s** (`%s`, %s): %s%s" % (
            "  " * depth, node["title"], node["id"], node["decision"], node["owner_query"],
            "" if is_page(node) else ". " + (node.get("reason") or "no reason given")))
    if head.get("out_of_scope"):
        out += ["", "## Out of scope", ""]
        out += ["- **%s:** %s" % (i["topic"], i["reason"]) for i in head["out_of_scope"]]
    return "\n".join(out) + "\n"


CSS = """
:root{color-scheme:light dark;--bg:#f6f8fb;--card:#fff;--ink:#14202e;--soft:#5a6878;--line:#d8e0ea;--core:#1f3a5f;--outer:#7fa3cc}
@media(prefers-color-scheme:dark){:root{--bg:#0f1620;--card:#172230;--ink:#e8eef5;--soft:#9fb0c2;--line:#2a3a4d;--core:#8fb8e8;--outer:#47688c}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:1000px;margin:auto;padding:32px 20px}h1{margin:0 0 8px;font-size:1.8rem}h2{margin:32px 0 12px;font-size:1.2rem}
dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 16px;margin:0}dt{color:var(--soft)}dd{margin:0}
.bar{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 12px}input,select{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:8px 10px}input{flex:1;min-width:200px}
details{margin:6px 0 6px calc(var(--d)*24px);background:var(--card);border:1px solid var(--line);border-left:5px solid var(--outer);border-radius:6px}
details.core{border-left-color:var(--core)}details.out{border-style:dashed;border-left-width:1px;opacity:.8}
summary{cursor:pointer;padding:10px 14px}summary small{color:var(--soft)}.body{padding:0 14px 12px}.tag{float:right;font-size:.8rem;color:var(--soft)}
@media(max-width:600px){details{margin-left:calc(var(--d)*10px)}dl{grid-template-columns:1fr}dt{margin-top:6px}}
"""

SCRIPT = """
const q=document.getElementById('q'),d=document.getElementById('d'),all=[...document.querySelectorAll('details')],n=document.getElementById('n');
function run(){const t=q.value.toLowerCase();let c=0;for(const e of all){const ok=(!t||e.textContent.toLowerCase().includes(t))&&(!d.value||e.dataset.decision===d.value);e.hidden=!ok;c+=ok}n.textContent=c+' of '+all.length}
q.oninput=run;d.onchange=run;run();
"""


def html(data):
    """One HTML file with no external request."""
    head = data["map"]
    names = {n["id"]: n["title"] for n in data["nodes"]}
    e = lambda value: escape(str(value), quote=True)
    rows = []
    for depth, node in walk(data):
        facts = [("Reason", node.get("reason")), ("Goes into", names.get(node.get("target"))),
                 ("Intent", node["intent"]), ("URL", node.get("url")), ("Status", node.get("status")),
                 ("Priority", node.get("priority")), ("Own input", node.get("unique_input")),
                 ("Other queries", ", ".join(node.get("query_network") or [])),
                 ("Entities", ", ".join(node.get("entities") or [])),
                 ("Attributes", ", ".join(node.get("attributes") or [])),
                 ("Questions", " / ".join(node.get("questions") or [])),
                 ("Links to", "; ".join("%s (%s)" % (names.get(l["to"], l["to"]), l["reason"])
                                         for l in node.get("links_to") or [])),
                 ("Metrics", "; ".join("%s: %s (%s, %s, %s)" % (
                     m.get("name"), m.get("value"), m.get("source"), m.get("date"), m.get("origin"))
                     for m in node.get("metrics") or []))]
        rows.append(
            '<details class="%s" data-decision="%s" style="--d:%d"><summary><span class="tag">%s</span>'
            '<strong>%s</strong><br><small>%s</small></summary><dl class="body">%s</dl></details>' % (
                e(node["section"] if is_page(node) else "out"), e(node["decision"]), min(depth, 5),
                e(node["decision"]), e(node["title"]), e(node["owner_query"]),
                "".join("<dt>%s</dt><dd>%s</dd>" % (label, e(value)) for label, value in facts if value)))
    options = "".join('<option>%s</option>' % e(x) for x in sorted({n["decision"] for n in data["nodes"]}))
    summary = "".join("<dt>%s</dt><dd>%s</dd>" % (label, e(head[key])) for label, key in (
        ("Source context", "source_context"), ("Central entity", "central_entity"),
        ("Audience", "audience"), ("Market", "market")))
    scope = "".join("<dt>%s</dt><dd>%s</dd>" % (e(i["topic"]), e(i["reason"]))
                    for i in head.get("out_of_scope") or [])
    return (
        '<!DOCTYPE html>\n<html lang="%s"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'
        "<style>%s</style></head><body><main><h1>%s</h1><dl>%s</dl><h2>Pages and decisions</h2>"
        '<div class="bar"><input id="q" type="search" placeholder="Search the map" aria-label="Search the map">'
        '<select id="d" aria-label="Decision"><option value="">All decisions</option>%s</select>'
        '<span id="n" role="status"></span></div>%s%s</main><script>%s</script></body></html>\n' % (
            e(head["language"]), e(head["name"]), CSS, e(head["name"]), summary, options, "".join(rows),
            "<h2>Out of scope</h2><dl>%s</dl>" % scope if scope else "", SCRIPT))

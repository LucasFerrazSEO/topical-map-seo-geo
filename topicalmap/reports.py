"""Coverage against a Search Console export, and comparison of two maps."""

import csv
import io
import re

from .model import MapError, is_page, normalize, queries_of, read_text

# Search Console exports in English, Portuguese and Spanish.
COLUMNS = (
    ("query", ("query", "queries", "consulta", "consultas")),
    ("page", ("page", "pages", "pagina", "paginas", "url")),
    ("clicks", ("clicks", "cliques", "clics")),
    ("impressions", ("impressions", "impressoes", "impresiones")),
    ("position", ("position", "posicao", "posicion")),
)


def _whole(text):
    # One or two digits after the last mark are decimals. Three are a thousands group.
    digits = re.sub(r"\D", "", re.sub(r"[.,]\d{1,2}$", "", (text or "").strip()))
    return int(digits) if digits else 0


def read_gsc(path):
    """Rows with query, page (may be empty), clicks and impressions."""
    text = read_text(path)
    lines = text.splitlines()
    if not lines:
        raise MapError("%s is empty" % path)
    delimiter = max(",;\t", key=lines[0].count)
    reader = csv.reader(io.StringIO(text), delimiter=delimiter)
    found = {}
    for index, name in enumerate(next(reader)):
        words = normalize(name).split()
        for key, options in COLUMNS:
            if key not in found and any(w in options for w in words):
                found[key] = index
                break
    for key in ("query", "impressions"):
        if key not in found:
            raise MapError("%s has no %s column: export the Queries report of Search Console" % (path, key))
    rows = []
    for row in reader:
        if len(row) <= max(found["query"], found["impressions"]) or not row[found["query"]].strip():
            continue

        def cell(key):
            index = found.get(key)
            return row[index].strip() if index is not None and index < len(row) else ""

        rows.append({
            "query": cell("query"),
            "page": cell("page"),
            "clicks": _whole(cell("clicks")),
            "impressions": _whole(cell("impressions")),
        })
    return rows


def _same_url(first, second):
    def split(url):
        host, _, path = re.sub(r"^https?://(www\.)?", "", url.strip().lower()).split("#")[0].partition("/")
        return host, path.strip("/")
    (host_a, path_a), (host_b, path_b) = split(first), split(second)
    # The map may store only the path, and then there is no host to compare.
    return path_a == path_b and (not host_a or not host_b or host_a == host_b)


def coverage(data, rows, minimum=10):
    """Cross the map with Search Console rows. Queries match by exact text."""
    owner = {}
    for node in data["nodes"]:
        if is_page(node):
            for query in queries_of(node):
                owner.setdefault(query, node)
    totals = {n["id"]: {"impressions": 0, "clicks": 0} for n in data["nodes"] if is_page(n)}
    unmapped, other_url = {}, {}
    for row in rows:
        node = owner.get(normalize(row["query"]))
        if node is None:
            entry = unmapped.setdefault(row["query"], {"impressions": 0, "clicks": 0})
        else:
            entry = totals[node["id"]]
            if row["page"] and node.get("url") and not _same_url(row["page"], node["url"]):
                key = (row["query"], node["id"], row["page"])
                other_url[key] = other_url.get(key, 0) + row["impressions"]
        entry["impressions"] += row["impressions"]
        entry["clicks"] += row["clicks"]
    by_impressions = lambda item: (-item["impressions"], item.get("query") or item.get("id"))
    return {
        "nodes_with_impressions": sorted(
            (dict(id=i, **t) for i, t in totals.items() if t["impressions"]), key=by_impressions),
        "nodes_without_impressions": sorted(i for i, t in totals.items() if not t["impressions"]),
        "queries_outside_the_map": sorted(
            (dict(query=q, **t) for q, t in unmapped.items() if t["impressions"] >= minimum),
            key=by_impressions),
        "queries_on_another_url": sorted(
            (dict(query=q, id=i, page=p, impressions=n) for (q, i, p), n in other_url.items()
             if n >= minimum), key=by_impressions),
    }


def diff(old, new):
    """Nodes added, removed and changed between two versions of a map."""
    before = {n["id"]: n for n in old["nodes"]}
    after = {n["id"]: n for n in new["nodes"]}
    changed = {}
    for node_id in before.keys() & after.keys():
        a, b = before[node_id], after[node_id]
        fields = {
            f: {"from": a.get(f), "to": b.get(f)}
            for f in sorted(a.keys() | b.keys())
            if (a.get(f) or None) != (b.get(f) or None)
        }
        if fields:
            changed[node_id] = fields
    return {
        "added": sorted(after.keys() - before.keys()),
        "removed": sorted(before.keys() - after.keys()),
        "changed": dict(sorted(changed.items())),
    }

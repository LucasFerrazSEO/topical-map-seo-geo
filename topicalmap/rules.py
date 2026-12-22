"""Validation rules. Each finding is (level, rule, node id or None, message).

The similarity threshold is a review aid chosen by this project. It is not a
number published by Google or by any other search engine.
"""

import re

from . import model
from .model import is_page, normalize, queries_of

ERROR = "error"
WARNING = "warning"
DEFAULT_SIMILARITY = 0.75

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Words that rarely change the intent of a query (en, pt, es).
STOPWORDS = frozenset(
    "a an the of for to in on and or is are do does how what "
    "o os as um uma de do da dos das para por em no na e ou que como "
    "el la los las un una del en y con".split()
)

RULES = {
    "TM00": (ERROR, "The file follows the format"),
    "TM01": (ERROR, "Each owner query belongs to one page"),
    "TM02": (ERROR, "Parents exist and do not form a cycle"),
    "TM03": (ERROR, "Every number has a source, a date and an origin"),
    "TM04": (ERROR, "Merge, section and skip say why, and where the content goes"),
    "TM05": (ERROR, "Links point to nodes that are pages"),
    "TM06": (WARNING, "Child pages receive at least one link"),
    "TM07": (WARNING, "Outer pages lead to a core page"),
    "TM08": (WARNING, "New pages have something of their own to say"),
    "TM09": (WARNING, "Sibling pages do not own nearly the same query"),
    "TM10": (WARNING, "The map says what it leaves out"),
    "TM11": (WARNING, "A query is not claimed by two pages"),
    "TM12": (WARNING, "Pages list the questions they answer"),
}


def _filled(value):
    return isinstance(value, str) and bool(value.strip())


def _tokens(query):
    words = normalize(query).split()
    kept = [w for w in words if w not in STOPWORDS]
    return set(kept or words)


def similarity(first, second):
    """Jaccard index over the words of two queries, without stopwords."""
    a, b = _tokens(first), _tokens(second)
    return len(a & b) / len(a | b) if a | b else 0.0


def _structure(data):
    """TM00 and TM03. The remaining rules only run on a well-formed file."""
    found = []

    def bad(node, message, rule="TM00"):
        found.append((ERROR, rule, node, message))

    if data.get("spec_version") != model.SPEC_VERSION:
        bad(None, 'spec_version must be "%s"' % model.SPEC_VERSION)
    for key in data:
        if key not in ("$schema", "spec_version", "map", "nodes"):
            bad(None, 'unknown top-level field "%s"' % key)

    header = data.get("map")
    if not isinstance(header, dict):
        bad(None, '"map" must be an object')
    else:
        for field in model.MAP_REQUIRED:
            if not _filled(header.get(field)):
                bad(None, 'map.%s is empty' % field)
        for field in header:
            if field not in model.MAP_FIELDS:
                bad(None, 'unknown field map.%s' % field)
        if "fictional" in header and not isinstance(header["fictional"], bool):
            bad(None, "map.fictional must be true or false")
        if "updated" in header and not (
            isinstance(header["updated"], str) and DATE_PATTERN.match(header["updated"])
        ):
            bad(None, "map.updated must be YYYY-MM-DD")
        scope = header.get("out_of_scope", [])
        if not isinstance(scope, list) or any(
            not isinstance(i, dict) or set(i) != {"topic", "reason"}
            or not _filled(i["topic"]) or not _filled(i["reason"]) for i in scope
        ):
            bad(None, 'map.out_of_scope must list objects with "topic" and "reason"')

    nodes = data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        bad(None, '"nodes" must be a list with at least one node')
        return found

    seen = set()
    for position, node in enumerate(nodes, 1):
        if not isinstance(node, dict):
            bad(None, "node %d must be an object" % position)
            continue
        label = node.get("id") if _filled(node.get("id")) else "#%d" % position
        for field in model.NODE_REQUIRED:
            if not _filled(node.get(field)):
                bad(label, "%s is empty" % field)
        for field in node:
            if field not in model.CSV_FIELDS:
                bad(label, 'unknown field "%s"' % field)
        if _filled(node.get("id")):
            if not ID_PATTERN.match(node["id"]):
                bad(label, "id must use lower case letters, digits and single hyphens")
            if node["id"] in seen:
                bad(label, "id used by more than one node")
            seen.add(node["id"])
        for field, allowed in model.ENUMS.items():
            value = node.get(field)
            if field in node and value != "" and value not in allowed:
                bad(label, "%s must be one of: %s" % (field, ", ".join(allowed)))
        for field in ("parent", "target", "url"):
            if node.get(field) is not None and not isinstance(node[field], str):
                bad(label, "%s must be text or null" % field)
        for field in ("reason", "unique_input"):
            if field in node and not isinstance(node[field], str):
                bad(label, "%s must be text" % field)
        priority = node.get("priority")
        if "priority" in node and (
            isinstance(priority, bool) or not isinstance(priority, int) or not 1 <= priority <= 5
        ):
            bad(label, "priority must be a whole number from 1 to 5")
        for field in model.LIST_FIELDS:
            value = node.get(field, [])
            if not isinstance(value, list) or not all(_filled(v) for v in value):
                bad(label, "%s must be a list of texts" % field)
        links = node.get("links_to", [])
        if not isinstance(links, list) or any(
            not isinstance(l, dict) or set(l) != {"to", "reason"}
            or not _filled(l["to"]) or not _filled(l["reason"]) for l in links
        ):
            bad(label, 'links_to must list objects with "to" and "reason"')
        metrics = node.get("metrics", [])
        if not isinstance(metrics, list):
            bad(label, "metrics must be a list")
            continue
        for metric in metrics:
            if not isinstance(metric, dict) or not _filled(metric.get("name")):
                bad(label, "each metric needs a name", "TM03")
                continue
            name = metric["name"]
            value = metric.get("value")
            if isinstance(value, bool) or not isinstance(value, (int, float, str)):
                bad(label, 'metric "%s" has no value' % name, "TM03")
            if not _filled(metric.get("source")):
                bad(label, 'metric "%s" has no source' % name, "TM03")
            if not (isinstance(metric.get("date"), str) and DATE_PATTERN.match(metric["date"])):
                bad(label, 'metric "%s" needs a date as YYYY-MM-DD' % name, "TM03")
            if metric.get("origin") not in model.ORIGINS:
                bad(label, 'metric "%s": origin must be one of: %s'
                    % (name, ", ".join(model.ORIGINS)), "TM03")
            for field in metric:
                if field not in ("name", "value", "source", "date", "origin"):
                    bad(label, 'metric "%s": unknown field "%s"' % (name, field))
    return found


def validate(data, threshold=DEFAULT_SIMILARITY):
    """Return the list of findings, errors first."""
    found = _structure(data)
    if any(rule == "TM00" for _, rule, _, _ in found):
        return found

    nodes = data["nodes"]
    by_id = {node["id"]: node for node in nodes}
    pages = [node for node in nodes if is_page(node)]

    def add(rule, node, message):
        found.append((RULES[rule][0], rule, node, message))

    # TM01 and TM11: who owns each query.
    owners = {}
    for node in pages:
        owners.setdefault(normalize(node["owner_query"]), []).append(node["id"])
    for query, ids in owners.items():
        if len(ids) > 1:
            add("TM01", ids[0], 'owner query "%s" is also owned by %s' % (query, ", ".join(ids[1:])))
    claimed = {}
    for node in pages:
        for query in queries_of(node):
            claimed.setdefault(query, []).append(node["id"])
    for query, ids in claimed.items():
        if len(ids) > 1 and len(owners.get(query, [])) < 2:
            add("TM11", ids[0], 'query "%s" is also claimed by %s' % (query, ", ".join(ids[1:])))

    # TM02: hierarchy.
    reported = set()
    for node in nodes:
        parent = node.get("parent")
        if not parent:
            continue
        if parent not in by_id:
            add("TM02", node["id"], 'parent "%s" does not exist' % parent)
            continue
        if is_page(node) and not is_page(by_id[parent]):
            add("TM02", node["id"], 'parent "%s" is not a page (decision: %s)'
                % (parent, by_id[parent]["decision"]))
        trail, current = [node["id"]], parent
        while current in by_id and current not in trail:
            trail.append(current)
            current = by_id[current].get("parent")
        if current in trail:
            cycle = frozenset(trail[trail.index(current):])
            if cycle not in reported:
                reported.add(cycle)
                add("TM02", node["id"], "parents form a cycle: %s" % ", ".join(sorted(cycle)))

    # TM04: decisions that remove a page.
    for node in nodes:
        if is_page(node):
            continue
        if not _filled(node.get("reason")):
            add("TM04", node["id"], 'decision "%s" has no reason' % node["decision"])
        if node["decision"] in ("merge", "section"):
            target = node.get("target")
            if not target:
                add("TM04", node["id"], 'decision "%s" needs a target page' % node["decision"])
            elif target not in by_id:
                add("TM04", node["id"], 'target "%s" does not exist' % target)
            elif not is_page(by_id[target]):
                add("TM04", node["id"], 'target "%s" is not a page' % target)

    # TM05: links.
    outgoing = {node["id"]: set() for node in pages}
    incoming = {node["id"]: set() for node in pages}
    for node in nodes:
        for link in node.get("links_to") or []:
            to = link["to"]
            if to not in by_id:
                add("TM05", node["id"], 'link to "%s", which does not exist' % to)
            elif to == node["id"]:
                add("TM05", node["id"], "the page links to itself")
            elif not is_page(by_id[to]):
                add("TM05", node["id"], 'link to "%s", which is not a page (decision: %s)'
                    % (to, by_id[to]["decision"]))
            elif is_page(node):
                outgoing[node["id"]].add(to)
                incoming[to].add(node["id"])

    for node in pages:
        # TM06. Pages without a parent are assumed to be in the site navigation.
        if node.get("parent") and not incoming[node["id"]]:
            add("TM06", node["id"], "no page of the map links here")
        # TM07.
        if node["section"] == "outer":
            reached, queue = {node["id"]}, [node["id"]]
            while queue:
                for to in outgoing[queue.pop()] - reached:
                    reached.add(to)
                    queue.append(to)
            if not any(by_id[i]["section"] == "core" for i in reached):
                add("TM07", node["id"], "following its links never reaches a core page")
        # TM08.
        if node["decision"] == "create" and not _filled(node.get("unique_input")):
            add("TM08", node["id"], "unique_input is empty: what does this page add to the current results?")
        # TM12.
        if not node.get("questions"):
            add("TM12", node["id"], "no question listed")

    # TM09: one page per variation of the same query.
    for i, first in enumerate(pages):
        for second in pages[i + 1:]:
            if first.get("parent") != second.get("parent"):
                continue
            if normalize(first["owner_query"]) == normalize(second["owner_query"]):
                continue
            score = similarity(first["owner_query"], second["owner_query"])
            if score >= threshold:
                add("TM09", first["id"], '"%s" and "%s" (%s) share %d%% of their words: '
                    "check whether one page answers both"
                    % (first["owner_query"], second["owner_query"], second["id"], round(score * 100)))

    # TM10.
    if not data["map"].get("out_of_scope"):
        add("TM10", None, "map.out_of_scope is empty")

    return sorted(found, key=lambda f: (f[0] != ERROR, f[1], f[2] or ""))

"""Reading, writing and normalising topical maps. Python standard library only."""

import csv
import io
import json
import re
import unicodedata

SPEC_VERSION = "1.0"
SCHEMA_URL = (
    "https://raw.githubusercontent.com/LucasFerrazSEO/topical-map-seo-geo/"
    "main/spec/topical-map.schema.json"
)

TYPES = ("pillar", "cluster", "support")
SECTIONS = ("core", "outer")
INTENTS = ("informational", "commercial", "transactional", "navigational")
DECISIONS = ("create", "keep", "improve", "merge", "section", "skip")
PAGE_DECISIONS = ("create", "keep", "improve")
STATUSES = ("planned", "briefed", "drafted", "published")
VALUES = ("high", "medium", "low")
ORIGINS = ("measured", "derived", "claimed")

MAP_REQUIRED = ("name", "source_context", "central_entity", "audience", "language", "market")
MAP_FIELDS = MAP_REQUIRED + ("fictional", "updated", "out_of_scope")
NODE_REQUIRED = ("id", "title", "type", "section", "owner_query", "intent", "decision")
LIST_FIELDS = ("query_network", "entities", "attributes", "questions")
CSV_FIELDS = (
    "id", "title", "type", "section", "parent", "owner_query", "query_network",
    "intent", "decision", "reason", "target", "url", "status", "priority",
    "business_value", "entities", "attributes", "questions", "unique_input",
    "links_to", "metrics",
)
ENUMS = {
    "type": TYPES, "section": SECTIONS, "intent": INTENTS,
    "decision": DECISIONS, "status": STATUSES, "business_value": VALUES,
}


class MapError(Exception):
    """The file cannot be read as a topical map."""


def normalize(text):
    """Lower case, no accents, no punctuation, single spaces."""
    text = unicodedata.normalize("NFKD", str(text))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    # \w keeps letters of every script, so non-Latin queries also work.
    return re.sub(r"[\W_]+", " ", text).strip()


def is_page(node):
    """True when the node is, or will be, a page of its own."""
    return node.get("decision") in PAGE_DECISIONS


def queries_of(node):
    """Owner query followed by the query network, normalised, without repeats."""
    seen = []
    for query in [node.get("owner_query", "")] + list(node.get("query_network") or []):
        key = normalize(query)
        if key and key not in seen:
            seen.append(key)
    return seen


def read_text(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            return handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise MapError("cannot read %s: %s" % (path, exc)) from exc


def load(path):
    """Load a map from .json or .csv."""
    text = read_text(path)
    if str(path).lower().endswith(".csv"):
        return from_csv(text)
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise MapError("%s is not valid JSON: %s" % (path, exc)) from exc
    if not isinstance(data, dict):
        raise MapError("%s: the top level must be an object" % path)
    return data


def to_json(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def to_csv(data):
    """Flat version for spreadsheets. The "map" header is not part of the CSV."""
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(CSV_FIELDS)
    for node in data.get("nodes", []):
        row = []
        for field in CSV_FIELDS:
            value = node.get(field)
            if value is None or value == []:
                row.append("")
            elif field in LIST_FIELDS:
                row.append(" | ".join(value))
            elif field == "links_to":
                row.append(" | ".join("%s: %s" % (l["to"], l["reason"]) for l in value))
            elif field == "metrics":
                row.append(json.dumps(value, ensure_ascii=False))
            else:
                row.append(value)
        writer.writerow(row)
    return out.getvalue()


def _split(cell):
    return [part.strip() for part in cell.split("|") if part.strip()]


def from_csv(text, header=None):
    """Read the flat version. Pass `header` to restore the "map" object."""
    first = text.splitlines()[0] if text.strip() else ""
    # Spreadsheets in Portuguese and Spanish export with semicolons.
    delimiter = ";" if first.count(";") > first.count(",") else ","
    reader = csv.DictReader(io.StringIO(text), delimiter=delimiter)
    names = [n.strip() for n in (reader.fieldnames or [])]
    missing = [f for f in NODE_REQUIRED if f not in names]
    if missing:
        raise MapError("CSV without the column(s): %s" % ", ".join(missing))
    unknown = [n for n in names if n not in CSV_FIELDS]
    if unknown:
        raise MapError("CSV with unknown column(s): %s" % ", ".join(unknown))
    reader.fieldnames = names
    nodes = []
    for line, row in enumerate(reader, 2):
        if None in row:
            raise MapError("CSV line %d has more cells than columns" % line)
        node = {}
        for field in CSV_FIELDS:
            cell = (row.get(field) or "").strip()
            if field == "parent":
                node[field] = cell or None
            elif not cell:
                if field in NODE_REQUIRED:
                    node[field] = ""
            elif field in LIST_FIELDS:
                node[field] = _split(cell)
            elif field == "links_to":
                node[field] = []
                for part in _split(cell):
                    to, _, reason = part.partition(":")
                    node[field].append({"to": to.strip(), "reason": reason.strip()})
            elif field == "metrics":
                try:
                    node[field] = json.loads(cell)
                except ValueError as exc:
                    raise MapError("CSV line %d: metrics must be JSON" % line) from exc
            elif field == "priority":
                node[field] = int(cell) if cell.isdigit() else cell
            else:
                node[field] = cell
        if any(value for value in node.values()):
            nodes.append(node)
    if header is None:
        header = {field: "TODO" for field in MAP_REQUIRED}
        header["out_of_scope"] = []
    return {"$schema": SCHEMA_URL, "spec_version": SPEC_VERSION, "map": header, "nodes": nodes}


def blank():
    """Starting point written by `topicalmap init`."""
    return {
        "$schema": SCHEMA_URL,
        "spec_version": SPEC_VERSION,
        "map": {
            "name": "My topical map",
            "source_context": "TODO: who publishes this site, what it offers and how it earns money",
            "central_entity": "TODO: the one thing the whole site is about",
            "audience": "TODO: who searches and what they need to decide",
            "language": "en",
            "market": "TODO: country, region or city",
            "out_of_scope": [
                {"topic": "TODO: a topic you decided not to cover", "reason": "TODO: why"}
            ],
        },
        "nodes": [
            {
                "id": "main-service",
                "title": "TODO: page that carries the business",
                "type": "pillar",
                "section": "core",
                "parent": None,
                "owner_query": "TODO: main query",
                "query_network": [],
                "intent": "commercial",
                "decision": "create",
                "reason": "TODO: why this deserves a page",
                "status": "planned",
                "priority": 1,
                "business_value": "high",
                "entities": [],
                "attributes": [],
                "questions": ["TODO: question a customer really asks"],
                "unique_input": "TODO: what you have that the current results do not",
                "links_to": [{"to": "first-support-page", "reason": "TODO: why the reader needs this link"}],
                "metrics": [],
            },
            {
                "id": "first-support-page",
                "title": "TODO: page that helps the reader decide",
                "type": "support",
                "section": "outer",
                "parent": "main-service",
                "owner_query": "TODO: supporting query",
                "query_network": [],
                "intent": "informational",
                "decision": "create",
                "reason": "TODO: why this is not a section of the main page",
                "status": "planned",
                "priority": 2,
                "business_value": "medium",
                "entities": [],
                "attributes": [],
                "questions": ["TODO: question this page answers"],
                "unique_input": "TODO",
                "links_to": [{"to": "main-service", "reason": "TODO: why the reader needs this link"}],
                "metrics": [],
            },
        ],
    }

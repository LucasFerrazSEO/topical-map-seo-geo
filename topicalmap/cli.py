"""Command line for topical maps. No dependency, no API key, no network request."""

import argparse
import json
import os
import sys

from . import __version__, model, render, reports, rules
from .model import MapError


def _emit(text, args):
    if not args.output:
        sys.stdout.write(text)
        return
    if os.path.exists(args.output) and not args.force:
        raise MapError("%s already exists: use --force to replace it" % args.output)
    try:
        with open(args.output, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as exc:
        raise MapError("cannot write %s: %s" % (args.output, exc)) from exc
    sys.stderr.write("written: %s\n" % args.output)


def _load_checked(path):
    """Load a map that the other commands can rely on."""
    data = model.load(path)
    broken = [f for f in rules.validate(data) if f[1] == "TM00"]
    if broken:
        raise MapError("%s does not follow the format (%s). Run: topicalmap validate" % (path, broken[0][3]))
    return data


def cmd_init(args):
    _emit(model.to_json(model.blank()), args)
    return 0


def cmd_validate(args):
    failed = False
    results = []
    for path in args.maps:
        data = model.load(path)
        found = rules.validate(data, args.similarity)
        errors = sum(1 for f in found if f[0] == rules.ERROR)
        warnings = len(found) - errors
        failed = failed or bool(errors) or (args.strict and bool(warnings))
        if args.format == "json":
            results.append({
                "file": path, "errors": errors, "warnings": warnings,
                "findings": [{"level": l, "rule": r, "node": n, "message": m} for l, r, n, m in found],
            })
            continue
        for level, rule, node, message in found:
            text = "%s: %s" % (node, message) if node else message
            if args.format == "github":
                # Escapes required by GitHub workflow commands.
                text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
                name = path.replace("%", "%25").replace(":", "%3A").replace(",", "%2C")
                print("::%s file=%s,title=%s::%s" % (level, name, rule, text))
            else:
                print("%-7s %s  %s" % (level, rule, text))
        nodes = data.get("nodes") if isinstance(data.get("nodes"), list) else []
        pages = sum(1 for n in nodes if isinstance(n, dict) and model.is_page(n))
        print("%s: %d pages, %d topics that are not pages, %d error(s), %d warning(s)"
              % (path, pages, len(nodes) - pages, errors, warnings))
    if args.format == "json":
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return 1 if failed else 0


def cmd_rules(args):
    for rule, (level, text) in rules.RULES.items():
        print("%s  %-7s  %s" % (rule, level, text))
    return 0


def cmd_convert(args):
    source_is_csv = args.map.lower().endswith(".csv")
    if source_is_csv:
        header = model.load(args.header).get("map") if args.header else None
        text = model.to_json(model.from_csv(model.read_text(args.map), header))
        if not args.header:
            sys.stderr.write("the CSV has no map header: fill in the TODO fields or pass --header map.json\n")
    else:
        text = model.to_csv(_load_checked(args.map))
    _emit(text, args)
    return 0


def cmd_render(args):
    data = _load_checked(args.map)
    if args.to == "mermaid":
        text = render.mermaid(data, args.links)
    elif args.to == "markdown":
        text = render.markdown(data)
    else:
        text = render.html(data)
    _emit(text, args)
    return 0


def cmd_coverage(args):
    result = reports.coverage(_load_checked(args.map), reports.read_gsc(args.gsc), args.min_impressions)
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    limit = args.limit
    seen, missing = result["nodes_with_impressions"], result["nodes_without_impressions"]
    print("Pages with impressions: %d of %d" % (len(seen), len(seen) + len(missing)))
    for item in seen[:limit]:
        print("  %-40s %8d impressions %6d clicks" % (item["id"], item["impressions"], item["clicks"]))
    print("\nPages without impressions for the queries in the map: %d" % len(missing))
    for node_id in missing[:limit]:
        print("  %s" % node_id)
    outside = result["queries_outside_the_map"]
    print("\nQueries outside the map (%d or more impressions): %d" % (args.min_impressions, len(outside)))
    for item in outside[:limit]:
        print("  %-40s %8d impressions %6d clicks" % (item["query"], item["impressions"], item["clicks"]))
    other = result["queries_on_another_url"]
    if other:
        print("\nQueries where another URL appears: %d" % len(other))
        for item in other[:limit]:
            print("  %s: planned for %s, shown with %s (%d impressions)"
                  % (item["query"], item["id"], item["page"], item["impressions"]))
    print("\nQueries match by exact text. Search Console hides rare queries, so an absence is not proof of zero.")
    return 0


def cmd_diff(args):
    result = reports.diff(_load_checked(args.old), _load_checked(args.new))
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if not any(result.values()):
        print("no difference")
        return 0
    for node_id in result["added"]:
        print("added    %s" % node_id)
    for node_id in result["removed"]:
        print("removed  %s" % node_id)
    for node_id, fields in result["changed"].items():
        print("changed  %s" % node_id)
        for field, change in fields.items():
            print("           %s: %s -> %s" % (
                field, json.dumps(change["from"], ensure_ascii=False), json.dumps(change["to"], ensure_ascii=False)))
    return 0


def _threshold(text):
    try:
        value = float(text)
    except ValueError:
        value = -1
    if not 0 < value <= 1:
        raise argparse.ArgumentTypeError("use a number above 0 and up to 1")
    return value


def build_parser():
    parser = argparse.ArgumentParser(prog="topicalmap", description=__doc__)
    parser.add_argument("--version", action="version", version="topicalmap " + __version__)
    sub = parser.add_subparsers(dest="command", required=True, metavar="command")

    output = argparse.ArgumentParser(add_help=False)
    output.add_argument("-o", "--output", help="file to write (default: print)")
    output.add_argument("--force", action="store_true", help="replace the output file if it exists")

    p = sub.add_parser("init", parents=[output], help="write a blank map")
    p.set_defaults(run=cmd_init)

    p = sub.add_parser("validate", help="check one or more maps (exit code 1 on error)")
    p.add_argument("maps", nargs="+", metavar="map")
    p.add_argument("--strict", action="store_true", help="warnings also fail")
    p.add_argument("--similarity", type=_threshold, default=rules.DEFAULT_SIMILARITY,
                   help="share of words that makes two sibling queries suspicious (default: %(default)s)")
    p.add_argument("--format", choices=("text", "json", "github"), default="text")
    p.set_defaults(run=cmd_validate)

    p = sub.add_parser("rules", help="list the validation rules")
    p.set_defaults(run=cmd_rules)

    p = sub.add_parser("convert", parents=[output], help="JSON to CSV, or CSV to JSON")
    p.add_argument("map")
    p.add_argument("--header", metavar="map.json", help='JSON map whose "map" header goes with the CSV nodes')
    p.set_defaults(run=cmd_convert)

    p = sub.add_parser("render", parents=[output], help="draw the map")
    p.add_argument("map")
    p.add_argument("--to", choices=("mermaid", "markdown", "html"), default="mermaid")
    p.add_argument("--links", action="store_true", help="also draw the internal links (mermaid)")
    p.set_defaults(run=cmd_render)

    p = sub.add_parser("coverage", help="cross the map with a Search Console export")
    p.add_argument("map")
    p.add_argument("--gsc", required=True, metavar="export.csv")
    p.add_argument("--min-impressions", type=int, default=10)
    p.add_argument("--limit", type=int, default=20, help="lines per list (default: %(default)s)")
    p.add_argument("--format", choices=("text", "json"), default="text")
    p.set_defaults(run=cmd_coverage)

    p = sub.add_parser("diff", help="compare two versions of a map")
    p.add_argument("old")
    p.add_argument("new")
    p.add_argument("--format", choices=("text", "json"), default="text")
    p.set_defaults(run=cmd_diff)
    return parser


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", newline="\n")
    args = build_parser().parse_args(argv)
    try:
        return args.run(args)
    except MapError as exc:
        sys.stderr.write("error: %s\n" % exc)
        return 2

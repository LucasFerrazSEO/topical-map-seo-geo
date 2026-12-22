"""Check every example and the blank template against the JSON Schema (needs jsonschema)."""

import glob
import json
import os
import sys

from jsonschema import Draft202012Validator

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


schema = read(os.path.join(ROOT, "spec", "topical-map.schema.json"))
Draft202012Validator.check_schema(schema)
failed = False
for path in sorted(glob.glob(os.path.join(ROOT, "examples", "*", "map.json"))
                   + glob.glob(os.path.join(ROOT, "templates", "*.json"))):
    # The map with mistakes breaks rules on purpose, including the format of a metric.
    if "with-mistakes" in path:
        continue
    errors = list(Draft202012Validator(schema).iter_errors(read(path)))
    failed = failed or bool(errors)
    print(os.path.relpath(path, ROOT), "ok" if not errors else [e.message for e in errors])
sys.exit(1 if failed else 0)

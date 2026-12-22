"""Check that the sources in data/evidence.csv still answer."""

import csv
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(ROOT, "data", "evidence.csv"), encoding="utf-8", newline="") as handle:
    urls = sorted({row["url"] for row in csv.DictReader(handle) if row["url"]})
gone = 0
for url in urls:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; link-check/1.0)"})
    try:
        with urllib.request.urlopen(request, timeout=20) as answer:
            status = answer.status
    except urllib.error.HTTPError as exc:
        status = exc.code
    except OSError as exc:
        status = str(exc)
    # 403 and 429 are robots being refused, not a dead page.
    if status in (404, 410):
        gone += 1
    print(status, url)
sys.exit(1 if gone else 0)

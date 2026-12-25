#!/usr/bin/env python3
"""Validate the Muse Skills Catalog data files.

Checks:
- data/skills.json parses and has the expected shape
- entry count matches data/meta.json and the sum of category counts
- full_name values are unique and well-formed
- every entry has the required fields and a known category
- data/skills.csv row count matches the JSON entry count

Exit code 0 = valid, 1 = problems found (printed to stdout).
No third-party dependencies.
"""

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FIELDS = {
    "name", "full_name", "owner", "html_url", "description", "stars",
    "updated_at", "topics", "has_skill_md", "category",
    "summary_zh", "intro_zh", "suitable_for",
}


def main() -> int:
    problems = []

    data = json.loads((ROOT / "data" / "skills.json").read_text(encoding="utf-8"))
    meta = json.loads((ROOT / "data" / "meta.json").read_text(encoding="utf-8"))
    items = data["skills"] if isinstance(data, dict) and "skills" in data else data
    if not isinstance(items, list):
        print("FAIL: skills.json does not contain a list of entries")
        return 1

    if len(items) != meta["total"]:
        problems.append(f"entry count {len(items)} != meta total {meta['total']}")

    category_counts = meta["category_counts"]
    if sum(category_counts.values()) != meta["total"]:
        problems.append("category counts do not sum to meta total")

    seen = set()
    actual_counts = {}
    for i, entry in enumerate(items):
        missing = REQUIRED_FIELDS - entry.keys()
        if missing:
            problems.append(f"entry {i} ({entry.get('full_name')}) missing {sorted(missing)}")
            continue
        full_name = entry["full_name"]
        if full_name in seen:
            problems.append(f"duplicate full_name: {full_name}")
        seen.add(full_name)
        if "/" not in full_name or entry["owner"] != full_name.split("/")[0]:
            problems.append(f"malformed full_name/owner: {full_name} / {entry['owner']}")
        if not entry["html_url"].startswith("https://github.com/"):
            problems.append(f"unexpected html_url for {full_name}: {entry['html_url']}")
        if entry["category"] not in category_counts:
            problems.append(f"unknown category for {full_name}: {entry['category']}")
        actual_counts[entry["category"]] = actual_counts.get(entry["category"], 0) + 1

    for category, expected in category_counts.items():
        if actual_counts.get(category, 0) != expected:
            problems.append(
                f"category {category}: {actual_counts.get(category, 0)} entries, meta says {expected}"
            )

    with (ROOT / "data" / "skills.csv").open(encoding="utf-8", newline="") as fh:
        csv_rows = sum(1 for _ in csv.reader(fh)) - 1  # minus header
    if csv_rows != len(items):
        problems.append(f"skills.csv has {csv_rows} rows, skills.json has {len(items)} entries")

    if problems:
        print(f"FAIL: {len(problems)} problem(s)")
        for problem in problems[:50]:
            print(f"  - {problem}")
        return 1

    print(f"OK: {len(items)} entries, {len(category_counts)} categories, no duplicates, CSV in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())

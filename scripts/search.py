#!/usr/bin/env python3
"""Search the Muse Skills Catalog locally.

Usage:
    python3 scripts/search.py <keyword>        keyword search (name/description/annotations)
    python3 scripts/search.py --category 视频   list one category
    python3 scripts/search.py --top 20         top entries by stars
    python3 scripts/search.py --categories     list categories with counts

No third-party dependencies.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load():
    data = json.loads((ROOT / "data" / "skills.json").read_text(encoding="utf-8"))
    return data["skills"] if isinstance(data, dict) and "skills" in data else data


def show(entry):
    stars = entry.get("stars") or 0
    print(f"★{stars:<6} [{entry['category']}] {entry['full_name']}")
    print(f"         {entry['html_url']}")
    intro = (entry.get("intro_zh") or entry.get("summary_zh") or "").strip()
    if intro:
        print(f"         {intro[:120]}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Search the Muse Skills Catalog")
    parser.add_argument("keyword", nargs="?", help="keyword to search for")
    parser.add_argument("--category", help="only list this category")
    parser.add_argument("--top", type=int, metavar="N", help="show top N by stars")
    parser.add_argument("--categories", action="store_true", help="list categories")
    parser.add_argument("--limit", type=int, default=30, help="max results (default 30)")
    args = parser.parse_args()

    items = load()

    if args.categories:
        counts = {}
        for entry in items:
            counts[entry["category"]] = counts.get(entry["category"], 0) + 1
        for category, count in sorted(counts.items(), key=lambda kv: -kv[1]):
            print(f"{category}: {count}")
        return 0

    if args.top:
        results = sorted(items, key=lambda e: -(e.get("stars") or 0))[: args.top]
    elif args.category:
        results = [e for e in items if e["category"] == args.category]
        results.sort(key=lambda e: -(e.get("stars") or 0))
    elif args.keyword:
        needle = args.keyword.lower()
        def matches(entry):
            haystack = " ".join(
                str(entry.get(field) or "")
                for field in ("full_name", "description", "summary_zh", "intro_zh", "suitable_for", "category")
            ).lower()
            return needle in haystack
        results = [e for e in items if matches(e)]
        results.sort(key=lambda e: -(e.get("stars") or 0))
    else:
        parser.print_help()
        return 2

    for entry in results[: args.limit]:
        show(entry)
    print(f"\n{len(results)} result(s)" + (f", showing {args.limit}" if len(results) > args.limit else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())

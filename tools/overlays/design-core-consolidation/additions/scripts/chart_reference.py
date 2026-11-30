#!/usr/bin/env python3
"""Return bounded original chart guidance rows; no network or project writes."""
import argparse
import csv
import json
from pathlib import Path
import re

DATA = Path(__file__).resolve().parents[1] / 'data/charts.csv'


def search(query, limit=3):
    if not 1 <= limit <= 10:
        raise ValueError('limit must be between 1 and 10')
    terms = re.findall(r"[\w-]+", query.casefold())
    if not terms:
        return []
    with DATA.open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    ranked = []
    for index, row in enumerate(rows):
        text = ' '.join(v for k, v in row.items()
                        if k in ('Data Type', 'Keywords', 'Best Chart Type', 'When to Use')).casefold()
        score = sum(term in text for term in terms)
        if score:
            ranked.append((-score, index, row))
    return [row for _, _, row in sorted(ranked)[:limit]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['search'])
    parser.add_argument('query')
    parser.add_argument('--limit', type=int, default=3)
    args = parser.parse_args()
    try:
        matches = search(args.query, args.limit)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps({'matches': matches, 'boundary': 'Original guidance, not verified implementation or an automatic design decision.'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

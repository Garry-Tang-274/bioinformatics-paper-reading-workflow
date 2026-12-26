"""Compare row-weighted and group-weighted accuracy on the same predictions."""

import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from statistics import mean


def accuracy(rows, model):
    return Fraction(sum(row[model] == row["label"] for row in rows), len(rows))


def scores(groups):
    rows = [row for group in groups.values() for row in group]
    return {
        "rows": [accuracy(rows, m) for m in "AB"],
        "groups": [mean(accuracy(g, m) for g in groups.values()) for m in "AB"],
    }


def omit_each(groups):
    if len(groups) < 2:
        raise ValueError("Omitting a group requires at least two groups")
    for omitted in groups:
        kept = {k: v for k, v in groups.items() if k != omitted}
        result = scores(kept)
        by_row, by_group = result["rows"], result["groups"]
        yield omitted, by_row[0] - by_row[1], by_group[0] - by_group[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sensitivity", action="store_true",
                        help="show how the gap changes when each group is omitted")
    args = parser.parse_args()
    with Path(__file__).with_name("predictions.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    groups = defaultdict(list)
    for row in rows:
        groups[row["group"]].append(row)

    print("unit     n       A       B")
    for name, group in groups.items():
        print(f"{name:<8} {len(group):2} {str(accuracy(group, 'A')):>7} {str(accuracy(group, 'B')):>7}")

    for label, (a, b) in scores(groups).items():
        print(f"{label}: A={a}, B={b}, A-B={100 * float(a - b):+.3f} pp")

    if args.sensitivity:
        print("Omitted   A-B by row   A-B by group (pp)")
        for omitted, row_gap, group_gap in omit_each(groups):
            print(f"{omitted:<8} {float(100 * row_gap):+11.3f} {float(100 * group_gap):+14.3f}")


if __name__ == "__main__":
    main()

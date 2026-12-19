"""Compare row-weighted and group-weighted accuracy on the same predictions."""

import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from statistics import mean


def accuracy(rows, model):
    return Fraction(sum(row[model] == row["label"] for row in rows), len(rows))


def main():
    with Path(__file__).with_name("predictions.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    groups = defaultdict(list)
    for row in rows:
        groups[row["group"]].append(row)

    print("unit     n       A       B")
    for name, group in groups.items():
        print(f"{name:<8} {len(group):2} {str(accuracy(group, 'A')):>7} {str(accuracy(group, 'B')):>7}")

    for label, scores in [
        ("rows", [accuracy(rows, m) for m in "AB"]),
        ("groups", [mean(accuracy(g, m) for g in groups.values()) for m in "AB"]),
    ]:
        a, b = scores
        print(f"{label}: A={a}, B={b}, A-B={100 * float(a - b):+.3f} pp")


if __name__ == "__main__":
    main()

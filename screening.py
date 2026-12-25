"""Summarize one title/abstract screening decision per record."""
import argparse
import csv
from collections import Counter

DECISIONS = ("include", "exclude", "maybe", "pending")


def summarize(stream):
    reader = csv.DictReader(stream)
    if not {"id", "decision", "reason"}.issubset(reader.fieldnames or []):
        raise ValueError("Expected columns id, decision, reason")
    seen, counts, reasons = set(), Counter(), Counter()
    for row in reader:
        record = (row["id"] or "").strip()
        decision = (row["decision"] or "").strip().lower() or "pending"
        reason = (row["reason"] or "").strip() or "Unspecified"
        if not record or record in seen:
            raise ValueError(f"Missing or duplicate ID at line {reader.line_num}")
        if decision not in DECISIONS:
            raise ValueError(f"Unknown decision at line {reader.line_num}")
        seen.add(record)
        counts[decision] += 1
        if decision == "exclude":
            reasons[reason] += 1
    return counts, reasons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    try:
        with open(args.csv_path, encoding="utf-8-sig", newline="") as stream:
            counts, reasons = summarize(stream)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    total = sum(counts.values())
    decided = counts["include"] + counts["exclude"]
    print(f"Decided: {decided}/{total} ({decided / max(total, 1):.1%})")
    for label in DECISIONS:
        print(f"{label.title():12} {counts[label]}")
    if reasons:
        print("\nExclusion reasons")
        for reason, number in reasons.most_common():
            print(f"{number:4}  {reason}")


if __name__ == "__main__":
    main()

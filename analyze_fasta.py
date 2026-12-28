#!/usr/bin/env python3
"""Parse a nucleotide FASTA file and report sequence length, GC%, and composition."""
import argparse
import csv
from collections import Counter
from pathlib import Path

BASES = "ACGTUN"


def parse_fasta(path):
    """Yield (header, sequence) records from a FASTA file."""
    header = None
    chunks = []
    with open(path, encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    yield header, "".join(chunks).upper()
                header = line[1:].strip()
                if not header:
                    raise ValueError(f"Empty FASTA header at line {line_number}")
                chunks = []
            else:
                if header is None:
                    raise ValueError(f"Sequence data before first FASTA header (line {line_number})")
                chunks.append("".join(line.split()))
    if header is not None:
        yield header, "".join(chunks).upper()


def analyze(header, sequence):
    if not sequence:
        raise ValueError(f"Sequence '{header}' is empty")
    counts = Counter(sequence)
    length = len(sequence)
    gc_count = counts["G"] + counts["C"]
    row = {
        "sequence_id": header,
        "length": length,
        "gc_count": gc_count,
        "gc_percent": round(gc_count / length * 100, 4),
    }
    for base in BASES:
        row[f"{base}_count"] = counts[base]
        row[f"{base}_percent"] = round(counts[base] / length * 100, 4)
    other_count = sum(n for base, n in counts.items() if base not in BASES)
    row["other_count"] = other_count
    row["other_percent"] = round(other_count / length * 100, 4)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fasta", help="Input nucleotide FASTA file")
    parser.add_argument("-o", "--output", default="sequence_stats.csv", help="Output CSV path")
    args = parser.parse_args()

    records = list(parse_fasta(args.fasta))
    if not records:
        parser.error("No FASTA records found in input file")

    rows = [analyze(header, sequence) for header, sequence in records]
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Analyzed {len(rows)} sequence(s) from {args.fasta}")
    print(f"Results written to: {output}")
    for row in rows:
        print(f"{row['sequence_id']}: length={row['length']} nt, GC={row['gc_percent']}%")


if __name__ == "__main__":
    main()

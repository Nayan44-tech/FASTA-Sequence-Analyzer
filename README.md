# FASTA Sequence Analyzer

A small Python command-line project that parses nucleotide FASTA files and reports sequence length, GC content, and nucleotide composition.

## Dataset used

The included example is the first 210 nucleotides of the public SARS-CoV-2 Wuhan-Hu-1 reference genome (NCBI RefSeq accession **NC_045512.2**). It is explicitly an excerpt, not the complete 29,903-nt genome.

- NCBI record: https://www.ncbi.nlm.nih.gov/nuccore/NC_045512.2
- Public FASTA source: https://github.com/CDCgov/SARS-CoV-2_Sequencing/blob/master/sequences/reference-NC_045512.fasta
- Included file: `data/NC_045512.2_excerpt.fasta`

## Requirements

- Python 3.8 or later
- No third-party packages required

## Run

From the project directory:

```bash
python3 analyze_fasta.py data/NC_045512.2_excerpt.fasta -o output/sequence_stats.csv
```

Use the same command with any other nucleotide FASTA file. The script supports multiple records in one file and wrapped sequence lines.

## Output

`output/sequence_stats.csv` contains one row per FASTA record with:

- Sequence identifier
- Length in nucleotides
- GC count and GC percentage
- Counts and percentages for A, C, G, T, U, and N
- Count and percentage of any other symbols

Percentages use the total sequence length as the denominator. GC% is `(G + C) / total length * 100`. Both DNA (T) and RNA (U) are accepted. Ambiguous and other symbols remain included in the denominator and are reported separately.

## Decisions and limitations

- The analyzer uses Python's standard library, so installation is simple.
- FASTA records are parsed by the script, not copied into the output by hand.
- The committed example is a 210-nt excerpt because the full public FASTA could not be retrieved in this execution environment. Download the full record from NCBI or the CDC GitHub source and rerun the same script for whole-genome statistics.
- This is a basic composition summary; it does not perform alignment, gene prediction, or biological interpretation.

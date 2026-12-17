# aicodetest

A test repository for the coding with AI course.

## Gene Sequence Analyzer

A Python CLI tool that queries NCBI to retrieve human gene sequences and reports basic statistics (length, GC content).

### Prerequisites

- Python 3.8+
- The `requests` library (installed via the included virtual environment)

### Quick Start

Activate the virtual environment and run:

```bash
# Activate the venv
source venv/bin/activate

# Run the analyzer
python gene_analyzer.py BRCA1
```

Or run directly without activating:

```bash
venv/bin/python gene_analyzer.py BRCA1
```

### Example Output

```
Searching for gene: BRCA1 …
  Gene ID : 672
  Found 50 RefSeq transcript(s)
  RefSeq  : NM_001408483.1 (canonical transcript)

============================================
  Gene            : BRCA1
  RefSeq          : NM_001408483.1
  Sequence Length : 4909 bp
  GC Content      : 45.06%
============================================
```

### Usage

```
python gene_analyzer.py <gene_name>
```

`gene_name` is the standard human gene symbol (e.g. `BRCA1`, `TP53`, `CFTR`). The search is case-insensitive.

### Reported Statistics

| Stat        | Description                                      |
|-------------|--------------------------------------------------|
| Gene        | Official gene symbol                             |
| RefSeq      | Longest RefSeq mRNA accession (canonical transcript) |
| Sequence Length | Length of the mRNA sequence in base pairs    |
| GC Content  | Percentage of guanine (G) and cytosine (C) bases |

### How It Works

1. Looks up the gene symbol in the NCBI **Gene** database to find the Gene ID.
2. Searches the NCBI **nuccore** database for all RefSeq mRNA transcripts of that gene.
3. Selects the longest transcript as the canonical sequence.
4. Computes and prints the sequence length and GC content.

All data is fetched via the free NCBI E-Utilities API — no API key required.

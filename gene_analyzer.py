#!/usr/bin/env python3
"""
Gene Sequence Analyzer
======================
Takes a human gene name as input, queries NCBI E-Utilities to retrieve its
RefSeq mRNA sequence, and reports basic statistics on stdout.

Dependencies: requests
"""

import sys
import time
import requests

NCBI_EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
ORGANISM = '"Homo sapiens"[Organism]'
MAX_TRANSCRIPTS = 50       # max transcript variants to consider
PAUSE = 0.35               # seconds between API calls (NCBI rate limit)


def _get(request_fn, **kwargs):
    """GET wrapper with retry on HTTP errors."""
    for attempt in range(3):
        try:
            resp = request_fn(**kwargs)
            resp.raise_for_status()
            return resp
        except requests.HTTPError:
            time.sleep(PAUSE * (attempt + 1))
    raise requests.HTTPError("Too many retries")


def search_gene(gene_name: str):
    """Search NCBI Gene database for a human gene and return its Gene ID."""
    def fetch(url, params):
        return _get(requests.get, url=url, params=params, timeout=30)

    url = f"{NCBI_EUTILS}/esearch.fcgi"
    params = {
        "db": "gene",
        "term": f'{gene_name}[Gene Name] AND {ORGANISM}',
        "rettype": "json",
        "retmode": "json",
        "retmax": 5,
    }
    resp = fetch(url, params)
    ids = resp.json()["esearchresult"]["idlist"]
    return ids[0] if ids else None


def find_refseq_mrna(gene_id: str):
    """Given a Gene ID, return a list of (accession, length) for RefSeq mRNAs.

    We batch all transcript IDs in a single efetch call, parse the FASTA,
    and sort by sequence length so the canonical transcript comes first.
    """
    # 1. Search nuccore for RefSeq mRNA of this gene
    def fetch(url, params):
        return _get(requests.get, url=url, params=params, timeout=30)

    url = f"{NCBI_EUTILS}/esearch.fcgi"
    params = {
        "db": "nuccore",
        "term": f"{gene_id}[Gene] AND refseq[mprop] AND mRNA[filter]",
        "rettype": "json",
        "retmode": "json",
        "retmax": MAX_TRANSCRIPTS,
    }
    resp = fetch(url, params)
    ids = resp.json()["esearchresult"]["idlist"]

    if not ids:
        return []

    # 2. Fetch all sequences in one call
    url = f"{NCBI_EUTILS}/efetch.fcgi"
    params = {
        "db": "nuccore",
        "id": ",".join(ids),
        "rettype": "fasta",
        "retmode": "text",
    }
    resp = fetch(url, params)

    # 3. Parse FASTA and collect (accession, full_seq)
    raw = resp.text.strip()
    entries = []
    for block in raw.split(">"):
        block = block.strip()
        if not block:
            continue
        header, *seq_lines = block.splitlines()
        accession = header.split()[0]          # e.g. NM_001005262.3
        sequence = "".join(seq_lines).upper()
        if len(sequence) > 0:
            entries.append((accession, sequence))

    # 4. Sort descending by length (longest first → canonical transcript)
    entries.sort(key=lambda e: len(e[1]), reverse=True)
    return entries


def gc_content(seq: str) -> float:
    """Return GC content as a percentage of total nucleotides (A/C/G/T)."""
    valid = sum(1 for c in seq if c in "ACGT")
    if valid == 0:
        return 0.0
    return ((seq.count("G") + seq.count("C")) / valid) * 100


def main():
    if len(sys.argv) < 2:
        print("Usage: python gene_analyzer.py <gene_name>")
        print("Example: python gene_analyzer.py BRCA1")
        sys.exit(1)

    gene_name = sys.argv[1].strip().upper()
    print(f"Searching for gene: {gene_name} …")

    # 1. Find the Gene ID
    gene_id = search_gene(gene_name)
    if not gene_id:
        print(f"Error: gene '{gene_name}' not found in NCBI Gene.")
        sys.exit(1)
    print(f"  Gene ID : {gene_id}")

    # 2. Find all RefSeq mRNA transcripts
    transcripts = find_refseq_mrna(gene_id)
    if not transcripts:
        print(f"Error: no RefSeq mRNA transcripts found for {gene_name}.")
        sys.exit(1)

    print(f"  Found {len(transcripts)} RefSeq transcript(s)")

    # 3. Use the longest transcript (canonical)
    refseq, sequence = transcripts[0]
    print(f"  RefSeq  : {refseq} (canonical transcript)")

    # 4. Compute and display stats
    length = len(sequence)
    gc = gc_content(sequence)

    print()
    print("=" * 44)
    print(f"  Gene            : {gene_name}")
    print(f"  RefSeq          : {refseq}")
    print(f"  Sequence Length : {length} bp")
    print(f"  GC Content      : {gc:.2f}%")
    print("=" * 44)


if __name__ == "__main__":
    main()

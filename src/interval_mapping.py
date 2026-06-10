"""Map genomic intervals to overlapping genes."""

import pandas as pd


def find_overlapping_genes(intervals: pd.DataFrame, genes: pd.DataFrame) -> pd.DataFrame:
    """
    Find genes that overlap GWAS/CNV intervals.

    A gene overlaps an interval if:
    - it is on the same chromosome
    - gene_start <= interval_end
    - gene_end >= interval_start
    """
    records = []

    for _, interval in intervals.iterrows():
        same_chr = genes[genes["chromosome"] == interval["chromosome"]].copy()

        overlaps = same_chr[
            (same_chr["start"] <= interval["end"]) &
            (same_chr["end"] >= interval["start"])
        ].copy()

        for _, gene in overlaps.iterrows():
            record = {
                "interval_id": interval["interval_id"],
                "interval_chr": interval["chromosome"],
                "interval_start": interval["start"],
                "interval_end": interval["end"],
                "trait": interval["trait"],
                "source": interval["source"],
                "phenotype_description": interval["phenotype_description"],
                "gene_id": gene["gene_id"],
                "gene_symbol": gene["gene_symbol"],
                "gene_start": gene["start"],
                "gene_end": gene["end"],
                "arabidopsis_ortholog": gene["arabidopsis_ortholog"],
                "function_annotation": gene["function_annotation"],
                "pathway": gene["pathway"],
            }
            records.append(record)

    return pd.DataFrame(records)

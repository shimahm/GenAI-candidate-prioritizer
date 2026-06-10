"""Data loading utilities."""

import pandas as pd


def load_intervals(path):
    """Load GWAS/CNV candidate intervals."""
    return pd.read_csv(path)


def load_gene_annotations(path):
    """Load gene annotation table."""
    return pd.read_csv(path)


def load_knowledge_base(path):
    """Load biological knowledge base."""
    return pd.read_csv(path)

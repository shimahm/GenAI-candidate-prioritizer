"""Configuration for the Brassica candidate gene prioritization project."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "example"
OUTPUT_DIR = BASE_DIR / "outputs"

INTERVAL_FILE = DATA_DIR / "candidate_intervals.csv"
GENE_ANNOTATION_FILE = DATA_DIR / "gene_annotations.csv"
KNOWLEDGE_BASE_FILE = DATA_DIR / "knowledge_base.csv"

REPORT_CSV = OUTPUT_DIR / "candidate_gene_report.csv"
REPORT_MD = OUTPUT_DIR / "candidate_gene_report.md"

# Keywords used to score biological relevance.
TRAIT_KEYWORDS = {
    "erucic_acid": ["erucic", "very-long-chain", "elongation", "FAE1", "fatty acid"],
    "linoleic_acid": ["linoleic", "oleate", "desaturase", "FAD2", "lipid"],
    "oil_content": ["oil", "seed", "fatty acid", "lipid", "biosynthesis"],
}

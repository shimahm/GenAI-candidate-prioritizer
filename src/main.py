"""Main entry point for the Brassica GenAI candidate gene prioritization prototype."""

from config import (
    INTERVAL_FILE,
    GENE_ANNOTATION_FILE,
    KNOWLEDGE_BASE_FILE,
    REPORT_CSV,
    REPORT_MD,
    TRAIT_KEYWORDS,
)
from data_loader import load_intervals, load_gene_annotations, load_knowledge_base
from interval_mapping import find_overlapping_genes
from retrieval import KnowledgeRetriever
from prioritization import prioritize_candidates
from report_generator import save_reports


def main():
    print("Loading input data...")
    intervals = load_intervals(INTERVAL_FILE)
    genes = load_gene_annotations(GENE_ANNOTATION_FILE)
    knowledge_base = load_knowledge_base(KNOWLEDGE_BASE_FILE)

    print("Mapping genes to candidate intervals...")
    mapped_genes = find_overlapping_genes(intervals, genes)

    print("Building retrieval system...")
    retriever = KnowledgeRetriever(knowledge_base)

    print("Prioritizing candidate genes...")
    results = prioritize_candidates(
        mapped_genes=mapped_genes,
        retriever=retriever,
        trait_keywords=TRAIT_KEYWORDS,
        top_k_docs=2
    )

    print("Saving reports...")
    save_reports(results, REPORT_CSV, REPORT_MD)

    print(f"Done. CSV report: {REPORT_CSV}")
    print(f"Done. Markdown report: {REPORT_MD}")


if __name__ == "__main__":
    main()

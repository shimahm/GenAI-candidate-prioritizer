"""Candidate gene prioritization logic."""

from typing import Dict, List
import pandas as pd


def keyword_relevance_score(text: str, keywords: List[str]) -> int:
    """Count how many trait-related keywords occur in the text."""
    text_lower = text.lower()
    return sum(1 for kw in keywords if kw.lower() in text_lower)


def prioritize_candidates(
    mapped_genes: pd.DataFrame,
    retriever,
    trait_keywords: Dict[str, List[str]],
    top_k_docs: int = 2
) -> pd.DataFrame:
    """
    Rank candidate genes based on annotation relevance and retrieved evidence.

    Scores are intentionally simple and interpretable for a prototype:
    - keyword_score: number of trait-related terms found in annotation/pathway
    - evidence_score: summed retrieval similarity from knowledge base
    - final_score: keyword_score + evidence_score
    """
    records = []

    for _, row in mapped_genes.iterrows():
        trait = row["trait"]
        keywords = trait_keywords.get(trait, [])

        query = " ".join([
            str(row["gene_symbol"]),
            str(row["trait"]),
            str(row["function_annotation"]),
            str(row["pathway"]),
            str(row["phenotype_description"])
        ])

        retrieved_docs = retriever.retrieve(query, top_k=top_k_docs)
        evidence_score = sum(doc["similarity"] for doc in retrieved_docs)

        annotation_text = f"{row['gene_symbol']} {row['function_annotation']} {row['pathway']}"
        keyword_score = keyword_relevance_score(annotation_text, keywords)

        final_score = keyword_score + evidence_score

        records.append({
            **row.to_dict(),
            "keyword_score": keyword_score,
            "evidence_score": round(evidence_score, 3),
            "final_score": round(final_score, 3),
            "retrieved_evidence_titles": "; ".join(doc["title"] for doc in retrieved_docs),
            "retrieved_evidence_text": " | ".join(doc["text"] for doc in retrieved_docs),
        })

    result = pd.DataFrame(records)

    if not result.empty:
        result = result.sort_values(
            by=["interval_id", "final_score"],
            ascending=[True, False]
        )

    return result

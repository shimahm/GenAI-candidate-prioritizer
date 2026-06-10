# GenAI-Assisted Candidate Gene Prioritization for Brassica Genomics

This repository contains a small prototype pipeline for **AI-assisted candidate gene prioritization** in plant breeding and genomics.

The workflow is designed around realistic Brassica research questions, such as:

* Which genes are located inside or near a GWAS/CNV interval?
* Which candidate genes are related to fatty acid biosynthesis?
* Can retrieved annotations and literature-like evidence help generate a biological interpretation?

The project demonstrates concepts used in modern GenAI/data science workflows:

* Retrieval-Augmented Generation (RAG)-style architecture
* semantic search using TF-IDF similarity
* candidate gene ranking
* structured evidence retrieval
* prompt-ready biological summaries
* reproducible Python workflow

> Note: This lightweight version does not require paid APIs. It uses local semantic retrieval with scikit-learn. The output can be used as context for an LLM, or the optional OpenAI API module can be connected later.

\---

## Project idea

In GWAS and CNV studies, researchers often obtain many candidate regions containing many genes. Manual interpretation is slow because it requires combining:

* genomic intervals
* gene annotations
* ortholog information
* pathway knowledge
* literature evidence
* trait information

This prototype automates part of that process.

\---

## Workflow

1. Load genomic intervals from GWAS/CNV results.
2. Load gene annotations.
3. Find genes overlapping each interval.
4. Retrieve relevant biological evidence using semantic similarity.
5. Rank candidate genes based on:

   * overlap with interval
   * keyword/pathway relevance
   * retrieved evidence score
6. Generate a structured candidate gene report.

\---

## Example use case

A CNV interval on chromosome A09 overlaps **FAE1**, a key gene involved in very-long-chain fatty acid elongation.  
The pipeline retrieves evidence related to erucic acid biosynthesis and prioritizes FAE1 as a strong candidate.

\---

## Repository structure

```text
brassica\_genai\_candidate\_prioritizer/
├── data/
│   └── example/
│       ├── candidate\_intervals.csv
│       ├── gene\_annotations.csv
│       └── knowledge\_base.csv
├── src/
│   ├── config.py
│   ├── data\_loader.py
│   ├── interval\_mapping.py
│   ├── retrieval.py
│   ├── prioritization.py
│   ├── report\_generator.py
│   └── main.py
├── outputs/
├── requirements.txt
└── README.md
```

\---

## Installation

```bash
git clone https://github.com/YOUR\_USERNAME/brassica\_genai\_candidate\_prioritizer.git
cd brassica\_genai\_candidate\_prioritizer

python -m venv venv
source venv/bin/activate   # on Linux/Mac
# venv\\Scripts\\activate    # on Windows

pip install -r requirements.txt
```

\---

## Run the example

```bash
python src/main.py
```

The results will be written to:

```text
outputs/candidate\_gene\_report.csv
outputs/candidate\_gene\_report.md
```

\---

## 


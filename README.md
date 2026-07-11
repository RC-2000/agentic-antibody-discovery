# Antibody Intelligence Agent [Prototype]

A LangGraph-based research assistant for antibody discovery that transforms an antibody identifier into a structured target assessment, epitope analysis, and design rationale.

The goal of this project is to combine **curated biological data retrieval**, **structural analysis**, and **LLM-based scientific reasoning** to accelerate early-stage antibody engineering workflows.

---

## Overview

Given an antibody name, identifier, or target protein, the Antibody Intelligence Agent generates:

1. **Target Summary**

   * Gene and protein identity
   * Biological function
   * Receptor and pathway context
   * Signaling mechanism
   * Expression profile
   * Druggability assessment
   * Existing therapeutic antibodies and biologics
   * Clinical validation
   * Advantages and disadvantages of targeting the protein

2. **Epitope Selection & Rationale**

   * Ligand-binding interfaces
   * Signaling interfaces
   * Membrane-proximal regions
   * Structural epitope considerations
   * Glycosylation effects
   * Conservation
   * Accessibility
   * Flexibility
   * Mutation frequency
   * Developability risks

3. **Engineering Considerations**

   * Blocking vs non-blocking binders
   * Agonist vs antagonist strategies
   * VHH suitability
   * Monovalent vs bivalent formats
   * Fc engineering considerations
   * ADCC/ADCP implications

All factual statements are designed to be supported by traceable evidence.

---

# Design Philosophy

The system separates:

## 1. Facts (programmatic)

Information that can be retrieved from authoritative databases:

* Protein identity
* Sequence
* Domains
* Expression
* Pathways
* Structures
* Ligands
* Clinical trials
* Existing therapeutics
* Mutations
* Glycosylation sites

## 2. Reasoning (AI-assisted)

Scientific interpretation requiring integration:

* Which epitope is therapeutically attractive?
* Should ligand binding be blocked?
* Is agonism desirable?
* Is a VHH format appropriate?
* What are the developability risks?

This separation improves reliability and reduces unsupported conclusions.

---

# Architecture

```
                 User
                  |
                  |
          Antibody Identifier
                  |
                  v
        Target Resolution Agent
                  |
                  v
        Biological Data Retrieval
                  |
       +----------+----------+
       |                     |
       v                     v
 Structural Analysis     Literature Mining
       |                     |
       +----------+----------+
                  |
                  v
          Scientific Reasoning Agent
                  |
                  v
            Citation Validator
                  |
                  v
             Final Report
```

---

# Technology Stack

## Workflow

* LangGraph
* LangChain

## Language Models

Supports OpenRouter-compatible models:

* Free/open-weight models for experimentation
* Premium models for higher-quality reasoning

## Data Sources

Potential integrations:

* UniProt
* NCBI Gene
* Gene Ontology
* Reactome
* Human Protein Atlas
* Open Targets
* ClinicalTrials.gov
* Protein Data Bank (PDB)
* AlphaFold Database
* PubMed

## Storage

Possible components:

* SQLite/PostgreSQL for metadata
* FAISS/Chroma for literature retrieval
* Local caching for reproducible analyses

---

# Example Workflow

Input:

```text
CD25
```

or:

```text
IL2RA
```

The system:

## 1. Target Resolution

The agent identifies:

```text
CD25
 |
 v
IL2RA (Interleukin-2 receptor subunit alpha)
```

The target resolver retrieves:

* Gene identity
* Protein sequence
* Extracellular domain architecture
* IL-2 receptor biology
* Expression profile
* Disease relevance

---

## 2. Structural Retrieval

The structural analysis agent identifies:

```text
PDB: 7F9W

CD25 in complex with Fab
```

The structure provides:

* Human CD25 extracellular domain
* Bound antibody Fab
* Antibody-antigen interface
* Candidate epitope information
* Structural context for engineering decisions

PDB 7F9W contains human IL-2 receptor alpha (CD25/IL2RA) and Fab heavy/light chains. It was determined by single-particle electron microscopy at 3.2 Å resolution.

---

## 3. Target Summary Generation

The agent generates:

```markdown
## Target Summary

### Gene / Protein

CD25 is the alpha subunit of the interleukin-2 receptor complex.

### Biological Function

The agent summarizes:
- receptor role
- IL-2 binding
- immune cell biology
- relevant signaling pathways

### Expression Profile

The agent evaluates:
- regulatory T cell expression
- activated immune cell expression
- disease-associated expression patterns

### Therapeutic Landscape

The agent evaluates:
- existing CD25-targeting antibodies
- clinical experience
- advantages and limitations
```

All factual statements are linked back to retrieved evidence.

---

## 4. Epitope Selection Analysis

Given the 7F9W structure, the agent evaluates:

```text
Candidate epitope
        |
        +--> overlaps IL-2 binding site?
        |
        +--> affects receptor signaling?
        |
        +--> accessible on native receptor?
        |
        +--> compatible with VHH format?
        |
        +--> suitable for Fc-mediated depletion?
```

The reasoning agent considers:

### Blocking strategy

Should the antibody:

* Block IL-2 binding?
* Preserve IL-2 signaling?
* Deplete CD25-positive cells?

### Therapeutic goal

Different goals may require different epitopes:

| Goal              | Preferred strategy                        |
| ----------------- | ----------------------------------------- |
| Receptor blockade | Epitope near ligand interface             |
| Cell depletion    | Accessible non-blocking epitope           |
| Agonism           | Stabilizing receptor-active conformations |

---

## 5. Engineering Recommendation

The final report provides:

```markdown
## Epitope Recommendation

Recommended epitope:
[generated]

Rationale:
[generated]

Potential risks:
[generated]

Suggested antibody format:
- IgG
- Fab
- VHH
- Fc fusion

Developability considerations:
[generated]
```

The system distinguishes between:

* experimentally observed structural information
* published biological evidence
* computational interpretation
* engineering recommendations

---

## Example Output

```markdown
Target:
CD25 / IL2RA

Structure:
7F9W

Primary question:
What epitope should be targeted to achieve the desired therapeutic mechanism?

Evidence collected:
✓ Protein annotations
✓ Expression data
✓ Clinical literature
✓ Structural complex
✓ Interface analysis

Recommendation:
Generated by integrating structural and biological evidence.
```

---

## Future Extension

For CD25-like targets, the pipeline can be extended with:

* automated epitope mapping from PDB structures
* interface residue identification
* solvent accessibility calculations
* glycan masking analysis
* conservation scoring
* antibody developability scoring
* downstream antibody design workflows

```
```


# Project Structure

Example:

```
antibody-intelligence-agent/

├── README.md
├── .env.example
├── requirements.txt
│
├── src/
│   ├── graph/
│   │   ├── workflow.py
│   │   └── state.py
│   │
│   ├── agents/
│   │   ├── target_agent.py
│   │   ├── epitope_agent.py
│   │   └── citation_agent.py
│   │
│   ├── tools/
│   │   ├── uniprot.py
│   │   ├── pdb.py
│   │   ├── pubmed.py
│   │   └── clinical_trials.py
│   │
│   └── prompts/
│       └── scientific_reasoning.py
│
├── data/
│   └── cache/
│
└── reports/
```

---

# Installation

Create environment:

```bash
conda create -n antibody-agent python=3.11
conda activate antibody-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create environment variables:

```bash
cp .env.example .env
```

Add:

```bash
OPENROUTER_API_KEY=your_key_here
```

---

# Running

Example:

```bash
python run.py \
    --antibody Pembrolizumab \
    --output reports/pd1_report.md
```

---

# Development Roadmap

## Phase 1 — Target Intelligence

* [ ] Antibody → target resolution
* [ ] UniProt integration
* [ ] Literature retrieval
* [ ] Citation-backed target reports

## Phase 2 — Structural Analysis

* [ ] PDB integration
* [ ] AlphaFold structure retrieval
* [ ] Domain annotation
* [ ] Epitope accessibility analysis

## Phase 3 — Epitope Reasoning

* [ ] Ligand interface analysis
* [ ] Conservation scoring
* [ ] Glycan-aware epitope ranking
* [ ] Developability assessment

## Phase 4 — Design Integration

Potential future integrations:

* Antibody sequence analysis
* VHH design workflows
* Structure prediction
* Protein engineering pipelines

---

# Principles

## Evidence first

The system should retrieve evidence before generating conclusions.

## Transparent reasoning

Recommendations should distinguish:

* Observed facts
* Literature-supported conclusions
* Expert interpretation

## Reproducibility

Every report should preserve:

* Data sources
* Model version
* Retrieval date
* Analysis parameters

---

# Disclaimer

This project is intended as a research and decision-support tool. Generated recommendations should be reviewed by domain experts and experimentally validated before use in therapeutic development.

# Heredity — Bayesian Genetic Trait Inference

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![CS50 AI](https://img.shields.io/badge/CS50AI-Project%202b-A51C30)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-2EA44F)
![Tests](https://img.shields.io/badge/Tests-unittest-blue)

A **Bayesian network** AI that infers the probability that each member of a family carries a particular gene and expresses a genetic trait (e.g. hearing impairment from GJB2), built for **CS50's Introduction to Artificial Intelligence with Python**.

## Overview

Each person carries **0, 1, or 2** copies of a target gene, and may or may not express an associated trait. Because gene copies are often unknown, they form a hidden (latent) state. This project uses observed evidence (who shows the trait) and family structure (who the parents are) to compute, for every person:

- a probability distribution over gene copies `{0, 1, 2}`
- a probability distribution over the trait `{True, False}`

## The Bayesian Network

Each person has two variables: **Gene** (0/1/2) and **Trait** (yes/no).

- A parent's **Gene** influences the child's **Gene** (genes are inherited).
- A person's **Gene** influences their own **Trait**.

A child inherits one gene copy from each parent, with a chance of mutation:
- Parent with **2** copies → passes the gene with probability `1 - mutation`
- Parent with **1** copy → passes the gene with probability `0.5`
- Parent with **0** copies → passes the gene with probability `mutation`

## Inference Method

The program enumerates every possible assignment of gene copies and traits across the family, computing the **joint probability** of each full assignment. It accumulates these into per-person marginal distributions and then **normalizes** so each distribution sums to 1. In short, conditional probabilities are computed by summing joint probabilities that match the evidence and normalizing.

## Key Functions

- `joint_probability(people, one_gene, two_genes, have_trait)` — joint probability of one full assignment.
- `update(probabilities, one_gene, two_genes, have_trait, p)` — accumulate a joint probability into the running totals.
- `normalize(probabilities)` — scale each distribution to sum to 1.

## Project Structure

```text
heredity/
├── heredity.py        # Bayesian inference implementation (CS50 distribution + my solution)
├── data/              # Sample family datasets (CSV)
│   ├── family0.csv
│   ├── family1.csv
│   └── family2.csv
├── test_heredity.py   # Unit tests
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.12
- No third-party dependencies (standard library only)

### Run

```powershell
python heredity.py data/family0.csv
```

**Expected output:**
```text
Harry:
  Gene:
    2: 0.0092
    1: 0.4557
    0: 0.5351
  Trait:
    True: 0.2665
    False: 0.7335
James:
  Gene:
    2: 0.1976
    1: 0.5106
    0: 0.2918
  Trait:
    True: 1.0000
    False: 0.0000
Lily:
  Gene:
    2: 0.0036
    1: 0.0136
    0: 0.9827
  Trait:
    True: 0.0000
    False: 1.0000
```

Each person's `Gene` and `Trait` values each sum to 1.

### Run Tests

```powershell
python -m unittest discover -s . -p "test*.py" -v
```

## Notes
- Larger families (`family1.csv`, `family2.csv`) take longer but run the same logic.
- Changing the `PROBS` constants adapts the model to any gene/trait pair.

## References
- [CS50 AI — Heredity Project](https://cs50.harvard.edu/ai/projects/2/heredity/)
- Conditional probability and Bayesian networks from CS50 AI Lecture 2.

## Author

**Nabeel Mirza**
- GitHub: [@nabeelmirza1105-a11y](https://github.com/nabeelmirza1105-a11y)
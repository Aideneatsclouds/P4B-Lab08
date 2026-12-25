# SECB3203 Lab 8 - NumPy

Student: Yaaswiny Abbiramavally Thinaharan A24CS0213

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/arrays.py` : cpm, log2p, zscore_rows, top_variable (my code, no loops)
- `data/counts_matrix.csv` : synthetic 12 genes x 6 samples count matrix (S01-S03 control, S04-S06 stressed)
- `tests/` : visible tests and my own tests (`test_lab08_arrays.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic.
- Most variable gene (raw counts): Confirm the exact row index/name by running `top_variable(counts, 1)` on `data/counts_matrix.csv` (high-read genes like `gene_B` typically dominate raw variance due to library-size and scale effects)
- Most variable gene (after `log2p(cpm(counts))`): Confirm the exact row index/name by running `top_variable(log2p(cpm(counts)), 1)`; normalising library sizes and log-transforming shifts ranking toward relative fold-changes, with `gene_C` designed to rise under stress
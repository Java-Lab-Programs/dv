# Experiment 02

## Problem Statement
Design a Python program using the SMS Spam Collection dataset to preprocess text messages, perform feature extraction using Bag-of-Words and TF-IDF techniques, and conduct basic natural language analysis to identify frequently occurring terms and message patterns.

## Technology Used
- Python (`pandas`, `scikit-learn`)

## Required Dataset
- **`spam.csv`** — SMS Spam Collection dataset *(not included in the lab manual; must be placed in the same directory as `Program.py`)*
  - Expected columns: `label` (e.g., `ham`, `spam`) and `message`.

## Source Code
See [Program.py](./Program.py).

## How to Run
```bash
python3 Program.py
```

## Expected Outcome
Sample console output shown in the manual:
```text
Message counts:
 label
ham     15
spam    14
Name: count, dtype: int64
Top 10 terms:
 free              6
claim              5
win                4
cash               3
congratulations    3
offer              3
reward             3
time               3
today              3
won                3
dtype: int64
```

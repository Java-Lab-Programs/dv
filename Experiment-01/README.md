# Experiment 01

## Problem Statement
Develop a Python program to read a CSV dataset into a Pandas DataFrame, handle missing values, compute summary statistics using NumPy, and generate appropriate visualizations using Matplotlib.

## Technology Used
- Python (`pandas`, `numpy`, `matplotlib`)

## Required Dataset
- **`student_data.csv`** *(not included in the lab manual; must be placed in the same directory as `Program.py`)*
  - Expected columns include: `Maths`, `Physics`, `Chemistry` (numerical marks columns).

## Source Code
See [Program.py](./Program.py).

## How to Run
```bash
python3 Program.py
```

## Expected Outcome
The program displays:
- The CSV dataset.
- Missing values present in each column.
- The dataset after replacing missing numerical values with the column mean.
- Mean, median and standard deviation of the subjects.
- A bar chart showing average marks (`Average Marks`).
- A histogram showing the distribution of Maths marks (`Maths Marks`).

Sample console output shown in the manual:
```text
Mean: Maths       78.000000
Physics     75.800000
Chemistry   77.666667
dtype: float64
Median: [78.  75.4 78.5]
Std Dev: Maths       8.144528
Physics     6.439462
Chemistry  10.656245
dtype: float64
```

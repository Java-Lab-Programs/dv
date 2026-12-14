# Experiment 05

## Problem Statement
Design and analyze an R program that utilizes probability distribution functions to calculate probabilities, generate distribution plots, and interpret statistical outcomes.

## Technology Used
- R (RStudio)

## Required Dataset
None (uses built-in R probability distribution functions: `dbinom`, `pnorm`, `dnorm`).

## Source Code
See [Program.R](./Program.R).

## How to Run (RStudio)
1. Open RStudio and select `File → New File → R Script` (or open `Program.R`).
2. Select the code and click **Run** (or run `source("Program.R")` in the R console).
3. View textual results in the **Console** and plots in the **Plots** pane.

## Expected Outcome
Console output shown in the manual:
```text
Binomial P(X=5): 0.2460938
Normal P(60<X<80): 0.6826895
Interpretation: probabilities show the likelihood of the outcomes.
```
Plots generated:
- **Binomial Distribution** (`Successes` vs `Probability`, vertical lines `type="h"`).
- **Normal Distribution** (`Value` vs `Density`, line curve `type="l"`).

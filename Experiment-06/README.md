# Experiment 06

## Problem Statement
A car manufacturer wants to understand how the weight of a vehicle affects its fuel efficiency. The company has collected data on different vehicle models, including their weight and Miles Per Gallon (MPG). Using the built-in `mtcars` dataset in R, perform the following:
- Develop a simple linear regression model to predict `mpg` based on `wt`.
- Visualize the relationship between vehicle weight and fuel efficiency using a scatter plot with the regression line.
- Interpret the slope and intercept of the regression model in the context of vehicle performance.
- Evaluate the goodness of fit using the R-squared value and comment on how well vehicle weight explains fuel efficiency.
- Provide a brief conclusion on whether reducing vehicle weight could potentially improve fuel efficiency.

## Technology Used
- R (RStudio)

## Required Dataset
- Built-in **`mtcars`** dataset in R (`data(mtcars)`).

## Source Code
See [Program.R](./Program.R).

## How to Run (RStudio)
1. Open `Program.R` in RStudio.
2. Select the code and click **Run**.
3. View the regression summary in the **Console** and the scatter plot with regression line in the **Plots** pane.

## Expected Outcome
Console output shown in the manual:
```text
Call:
lm(formula = mpg ~ wt, data = mtcars)

Residuals:
    Min      1Q  Median      3Q     Max
-4.5432 -2.3647 -0.1252  1.4096  6.8727

Coefficients:
            Estimate Std. Error t value Pr(>|t|)
(Intercept)  37.2851     1.8776  19.858  < 2e-16 ***
wt           -5.3445     0.5591  -9.559 1.29e-10 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1

Residual standard error: 3.046 on 30 degrees of freedom
Multiple R-squared:  0.7528, Adjusted R-squared:  0.7446
F-statistic: 91.38 on 1 and 30 DF,  p-value: 1.294e-10

Intercept: 37.28513
Slope: -5.344472
R-squared: 0.7528328
Interpretation: As vehicle weight increases, MPG decreases.
```
Plot generated:
- Scatter plot titled **"Weight vs Fuel Efficiency"** (`Weight (1000 lbs)` vs `Miles per Gallon`) with a red fitted regression line (`abline(model, col="red", lwd=2)`).

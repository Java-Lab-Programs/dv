# Experiment 07

## Problem Statement
A botanical research team wants to analyze measurements of different iris flowers to understand their characteristics and identify natural groups among the flowers. The dataset contains measurements such as sepal length, sepal width, petal length, and petal width. Using the built-in Iris Dataset in R, perform the following:
- Compute the mean, median, mode, and standard deviation for selected numerical attributes of the Iris Dataset.
- Apply the K-Means clustering algorithm to group the iris flowers based on their numerical measurements.
- Visualize the resulting clusters using an appropriate scatter plot and distinguish the identified groups.
- Interpret the statistical measures and explain what the clusters reveal about the characteristics of the iris flowers.
- Provide a brief conclusion on the usefulness of statistical analysis and K-Means clustering for identifying patterns in the dataset.

## Technology Used
- R (RStudio)

## Required Dataset
- Built-in **`iris`** dataset in R (`data(iris)`).

## Source Code
See [Program.R](./Program.R).

## How to Run (RStudio)
1. Open `Program.R` in RStudio.
2. Select the code and click **Run**.
3. View statistical measures and cluster centers in the **Console** and the scatter plot in the **Plots** pane.

## Expected Outcome
Console output shown in the manual:
```text
Mean: 5.843333
Median: 5.8
Mode: 5
Std. Deviation: 0.8280661
  Sepal.Length Sepal.Width Petal.Length Petal.Width
1     5.006000    3.428000     1.462000    0.246000
2     5.901613    2.748387     4.393548    1.433871
3     6.850000    3.073684     5.742105    2.071053
```
Plot generated:
- Scatter plot titled **"K-Means Clustering of Iris"** (`Sepal Length` vs `Petal Length`), colored into 3 clusters.

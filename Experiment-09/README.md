# Experiment 09: Wine Quality Dataset – Power BI Dashboard

## Problem Statement
A wine production company wants to improve the quality of its products by analyzing historical wine-quality data. The management has collected a Wine Quality dataset containing wine quality ratings and various physicochemical attributes such as acidity, sugar, alcohol, pH, and sulphates. As a data analyst, you are asked to develop an interactive Power BI dashboard to help the management understand the factors influencing wine quality and support data-driven decision-making. Using Power BI and suitable geographical datasets, perform the following:
- Import and pre-process the Wine Quality dataset by handling missing values, inconsistencies, and preparing the data for analysis.
- Analyse the distribution of wine quality ratings and identify the most common quality levels.
- Examine the relationship between physicochemical attributes and wine quality to determine meaningful patterns and trends.
- Create interactive visualizations, including bar charts, histograms, scatter plots, and slicers, to enable users to explore the data dynamically.
- Identify the key physicochemical factors influencing wine quality and present the insights and findings in a concise analytical report for the management.

## Technology Used
- Microsoft Power BI Desktop

## Required Dataset
- **`winequality.csv`** *(not included in the lab manual)*
  - Fields referenced in the manual: `Alcohol`, `Citric Acid`, `Fixed Acidity`, `Quality`, `Residual Sugar`, `Sulphates`, `Total Sulfur Dioxide`, `pH`, `Density`, `volatile_acidity` (plus derived `Quality (bin)` and `Count of Wines` measure/column in dashboard outputs).

## Step-by-Step Procedure

### Step 1: Import the Dataset
1. Open Power BI Desktop.
2. Select **Home → Get Data → Text/CSV**.
3. Select the `winequality.csv` file.
4. Click **Load**.
5. The dataset will appear in the **Data/Fields** pane.

### Step 2: Pre-process the Dataset
1. Select **Home → Transform Data → Transform Data**.
2. Check the column names and data types.
3. Make sure numerical columns such as `alcohol`, `pH`, and `quality` have appropriate numerical data types.
4. Check for blank or missing values.
5. If duplicate records are present, select **Remove Rows → Remove Duplicates**.
6. Click **Home → Close & Apply**.

### Step 3: Create a Wine Quality Distribution Chart
1. In the **Visualizations** pane, select **Clustered Column Chart**.
2. Drag `quality` to the **X-axis**.
3. Drag `quality` again to the **Y-axis/Values**.
4. Click the dropdown beside `quality` in **Values** and select **Count**.
5. Select **Format Visual → General → Title**.
6. Turn the title **On** and enter: `Wine Quality Distribution`.
   - *Purpose:* Shows the number of wines belonging to each quality rating.

### Step 4: Create an Alcohol vs Quality Scatter Plot
1. Select the **Scatter Chart** from the **Visualizations** pane.
2. Drag `alcohol` to the **X-axis**.
3. Drag `quality` to the **Y-axis**.
4. Drag `quality` to **Details** if Power BI requires it to display individual observations.
5. Set the title to: `Alcohol vs Wine Quality`.
   - *Purpose:* Helps identify whether alcohol content is associated with wine quality.

### Step 5: Create a Volatile Acidity vs Quality Scatter Plot
1. Select another **Scatter Chart**.
2. Drag `volatile_acidity` to the **X-axis**.
3. Drag `quality` to the **Y-axis**.
4. Drag `quality` to **Details**, if required.
5. Set the title to: `Volatile Acidity vs Quality`.

### Step 6: Create Average Alcohol by Quality Chart
1. Select **Clustered Column Chart**.
2. Drag `quality` to the **X-axis**.
3. Drag `alcohol` to the **Y-axis/Values**.
4. Click the dropdown beside `alcohol` and select **Average**.
5. Set the title to: `Average Alcohol by Quality`.

### Step 7: Create an Alcohol Distribution Histogram
1. Select the `alcohol` column.
2. Choose **New Group → Bin** and set an appropriate bin size.
3. Select a **Clustered Column Chart**.
4. Drag the created alcohol bin to the **X-axis**.
5. Drag `alcohol` to **Values** and select **Count**.
6. Set the title to: `Alcohol Distribution`.

### Step 8: Add Summary Cards
Summary cards provide quick numerical information about the dataset:
- **Card 1 – Average Quality:** Select **Card**, drag `quality` into Data/Fields, select **Average**, set title to `Average Quality`.
- **Card 2 – Average Alcohol:** Field: `alcohol`, Aggregation: **Average**, Title: `Average Alcohol`.
- **Card 3 – Average pH:** Field: `pH`, Aggregation: **Average**, Title: `Average pH`.
- **Card 4 – Number of Wines:** Field: `quality`, Aggregation: **Count**, Title: `Number of Wines`.
- Arrange the four cards at the top of the dashboard.

### Step 9: Add Slicers
- **Quality Slicer:** Select **Slicer** and drag `quality` into the Field area.
- **Alcohol Slicer:** Select another **Slicer** and drag `alcohol` into the Field area.
- **pH Slicer:** Select another **Slicer** and drag `pH` into the Field area.
- The slicers allow users to filter the dashboard interactively.

### Step 10: Arrange the Dashboard
Arrange all cards, charts, and slicers neatly on the report canvas.

## Expected Outcome (Dashboard Outputs in Manual)
- **Output 1 — Wine Quality Analysis Dashboard:**
  - KPI Cards: Total Records (`200`), Average Quality (`6.09`), Min Quality (`3`), Max Quality (`8`), Total Features (`12`).
  - Charts: Count of Wines by Quality (bar chart), Average Quality by Alcohol (%) (line chart), Quality Distribution (donut chart showing quality levels 3–8), Average Quality by Fixed Acidity (line chart), Top 10 Wines by Quality (bar chart), and interactive slicers (`Quality`, `Alcohol (%)`, `Fixed Acidity (g/dm³)`, `Citric Acid (g/dm³)`).
- **Output 2 — Wine Quality Analysis Dashboard:**
  - Line charts showing Average Quality across `Sulphates (g/dm³)`, `pH`, `Density (g/cm³)`, `Residual Sugar (g/dm³)`, `Total Sulfur Dioxide (mg/dm³)`, and `Volatile Acidity (g/dm³)` alongside attribute slicers.

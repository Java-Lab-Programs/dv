# Experiment 10: Pima Indians Diabetes Dataset – Power BI Dashboard

## Problem Statement
A healthcare organization wants to study patient records to identify patterns associated with diabetes and support early risk assessment. The analytics team has been provided with the Pima Indians Diabetes Dataset, containing patient information such as glucose level, BMI, age, insulin level, and diabetes outcome. Using Power BI, develop an interactive analytical dashboard to perform the following:
- Import the dataset and clean the patient records, handling missing or inconsistent values appropriately.
- Analyse the proportion of patients with positive and negative diabetes outcomes using suitable visualizations.
- Investigate how glucose level, BMI, age, and insulin level vary with respect to diabetes status.
- Create an interactive dashboard using charts, slicers, filters, cards, and other suitable visuals to explore diabetes-related patterns.
- Identify the most influential observable factors associated with diabetes and present the findings as a short healthcare analytics case study, including suitable recommendations for further analysis or preventive action.

## Technology Used
- Microsoft Power BI Desktop

## Required Dataset
- **`diabetes.csv`** — Pima Indians Diabetes Dataset *(not included in the lab manual)*
  - Fields referenced: `Pregnancies`, `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, `BMI`, `DiabetesPedigreeFunction`, `Age`, `Outcome`.

## Step-by-Step Procedure

### Step 1: Import the Dataset
1. Open Power BI Desktop.
2. Select **Home → Get Data → Text/CSV**.
3. Select `diabetes.csv`.
4. Click **Load**.

### Step 2: Clean the Dataset
1. Select **Home → Transform Data → Transform Data**.
2. Check that the columns have appropriate data types.
3. Select the `Glucose` column and choose **Transform → Replace Values** to replace `0` with `null`/blank.
4. Repeat the same process for:
   - `BloodPressure`
   - `SkinThickness`
   - `Insulin`
   - `BMI`
5. **Do not** change `Pregnancies` or `Outcome`.
6. Click **Home → Close & Apply**.

> **Note:** For this experiment, zero values in `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, and `BMI` are treated as missing/invalid measurements.

### Step 3: Create Diabetes Outcome Chart
1. Select the **Donut Chart** visual.
2. Drag `Outcome` to **Legend**.
3. Drag `Outcome` to **Values** and set aggregation to **Count**.
4. Set the title to: `Diabetes Outcome Distribution`.
   - *Purpose:* Shows the distribution of diabetic and non-diabetic cases.

### Step 4: Create Glucose vs BMI Scatter Plot
1. Select **Scatter Chart**.
2. Drag `Glucose` to the **X-axis**.
3. Drag `BMI` to the **Y-axis**.
4. Drag `Outcome` to **Legend** (and to **Details**, if required).
5. Set the title to: `Glucose vs BMI by Diabetes Status`.

### Step 5: Create Glucose vs Insulin Scatter Plot
1. Select another **Scatter Chart**.
2. Drag `Glucose` to the **X-axis**.
3. Drag `Insulin` to the **Y-axis**.
4. Drag `Outcome` to **Legend** (add `Outcome` to **Details**, if required).
5. Set the title to: `Glucose vs Insulin`.

### Step 6: Create Age vs Diabetes Chart
1. Select **Clustered Column Chart**.
2. Drag `Age` to the **X-axis**.
3. Drag `Outcome` to **Legend**.
4. Drag `Outcome` to **Values** and set aggregation to **Count**.
5. Set the title to: `Diabetes Distribution by Age`.

### Step 7: Create Average BMI by Diabetes Status
1. Select **Clustered Column Chart**.
2. Drag `Outcome` to the **X-axis**.
3. Drag `BMI` to **Values**.
4. Click the dropdown beside `BMI` and select **Average**.
5. Set the title to: `Average BMI by Diabetes Status`.

### Step 8: Add Summary Cards
- **Card 1 – Total Patients:** Select **Card**, drag `Outcome`, select **Count**, set title to `Total Patients`.
- **Card 2 – Average Glucose:** Field: `Glucose`, Aggregation: **Average**, Title: `Average Glucose`.
- **Card 3 – Average BMI:** Field: `BMI`, Aggregation: **Average**, Title: `Average BMI`.
- **Card 4 – Average Age:** Field: `Age`, Aggregation: **Average**, Title: `Average Age`.
- Arrange all four cards across the top of the dashboard.

### Step 9: Add Slicers
Create three slicers:
- **Outcome Slicer:** Select **Slicer** and drag `Outcome` into the Field area.
- **Age Slicer:** Select another **Slicer** and drag `Age` into the Field area.
- **BMI Slicer:** Select another **Slicer** and drag `BMI` into the Field area.
- The slicers allow users to interactively filter the dashboard.

### Step 10: Arrange the Dashboard
Arrange all cards, charts, and slicers on the report canvas.

## Expected Outcome (Dashboard Outputs in Manual)
- **Output 1 — Pima Indians Diabetes Analysis Dashboard:**
  - KPI Cards: Total Patients (`200`), Diabetic Patients (`65`), Non-Diabetic Patients (`135`), Diabetes Percentage (`32.50%`), Average Age (`31.99`), Avg Glucose Level (`109.24`).
  - Charts: Outcome Distribution (donut chart: `0 - No Diabetes` 67.5%, `1 - Diabetes` 32.5%), Diabetes by Age Group, Diabetes by BMI Group, Average Glucose by Outcome (`109.24` vs `140.68`), Diabetes by Pregnancies, Diabetes by Blood Pressure Range, Correlation: BMI vs Age (Scatter), and slicers (`Age Group`, `BMI Group`, `Outcome`, `Glucose Range`).
- **Output 2 — Pima Indians Diabetes Analysis Dashboard:**
  - Charts: Diabetes by Glucose Range, Diabetes by Skin Thickness Range, Diabetes by Insulin Range, Diabetes by Diabetes Pedigree Function (Range), and a **Diabetes Data Summary** table comparing Outcome `0` and `1` across Count of Patients, Average Age, Average BMI, Average Glucose, and Average Pregnancies.

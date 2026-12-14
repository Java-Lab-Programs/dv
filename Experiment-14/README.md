# Experiment 14: Retail Sales Performance Analysis Dashboard in Tableau

## Problem Statement
A retail company wants to evaluate its sales performance across different regions, customer age groups, product categories, and customer segments using Sales Dataset. The sales team has provided a dataset containing revenue, state, region, month, customer age, gender, and product category information. The management wants an interactive dashboard to identify profitable markets and understand revenue patterns. Using Tableau, perform the following analysis:
- Import and prepare the sales dataset by performing necessary data cleaning and transformation.
- Develop a choropleth map to compare revenue across states and identify the state generating the highest revenue.
- Create age groups using bins of size 10 and analyse revenue across different customer age groups.
- Use a donut chart and butterfly chart to compare the percentage contribution of revenue from different regions and male and female revenue across different product categories respectively.
- Create a calculated measure for average revenue by state and classify states as profitable or non-profitable based on the defined criterion and combine the visualizations into an interactive Tableau dashboard using slicers, filters, and summary cards, and provide key business insights and recommendations based on the analysis.

## Technology Used
- Tableau (Tableau Desktop / Tableau Public)

## Required Dataset
- **Sales Dataset** *(not included in the lab manual)*
  - Fields referenced: `State`, `Total` (revenue), `Month`, `Region`, `Category`, `Gender` (`F`/`M`), and customer age fields.

## Step-by-Step Procedure

### 1. Choropleth Map (Revenue by State)
1. Double-click on the `State` field under **Data**.
2. Drag and drop `Total` to **Label** and **Color** under the **Marks** section.
3. Select `SUM(Total)`, right-click → **Format** → under **Pane**, go to **Default → Numbers → Currency (Custom)**, set decimal places to `1`, and display units in **Millions**.
4. Rename the worksheet as `Map`.

### 2. Line Chart (Monthly Revenue Trend)
1. Drag and drop `Total` to **Rows**.
2. Convert `Month` from String to Date by right-clicking → **Change Data Type**, and drag it to **Columns**.
3. Drag and drop `Total` to **Label** under the **Marks** section.
4. Under **Marks**, select `SUM(Total)`, right-click → **Format** → under **Pane → Default → Numbers → Currency (Custom)**, set decimal places to `1`, display units in **Millions**.
5. Right-click on `Month` in **Columns** and select **Month** (continuous).
6. Rename the worksheet as `Line Chart`.

### 3. Donut Chart (Revenue Contribution by Region)
1. Drag and drop `Region` to **Columns** and `Total` to **Rows**.
2. Make a pie chart by selecting it under **Show Me**.
3. Drag and drop `Region` & `Total` to **Label** under the **Marks** section.
4. In **Label**, right-click `SUM(Total)` → **Quick Table Calculation → Percent of Total**.
5. Create a calculated field, rename it to `Zero Axis`, write code as `0`, and click **OK**.
6. Drag and drop `Zero Axis` twice to **Rows**.
7. Under **Marks**, two fields of `Zero Axis` will be present; go to the second, remove all fields, change the color to **white**, then increase the size in the 1st and decrease in the 2nd `Zero Axis`.
8. Right-click on the second `Zero Axis` in Rows, click **Dual Axis**, and select **Entire View** in the **Fit** tab.
9. Rename the worksheet as `Donut Chart`.

### 4. Butterfly Chart (Female vs Male Revenue by Product Category)
1. Drag and drop `Category` to the **Rows** shelf.
2. Create two calculated fields `Female` and `Male`:
   - For female revenue:
     ```tableau
     IF [Gender] = 'F' THEN [Total] END
     ```
   - Create the same for male revenue by changing `'F'` to `'M'`.
3. Drag and drop `Female` and `Male` to the **Columns** shelf.
4. Drag and drop `Zero Axis` between `Female` and `Male` revenue in **Columns**.
5. Select `Zero Axis` under the **Marks** section, select **Text** instead of Automatic, and drag `Category` to **Text**.
6. Edit the `Female` axis and select **Reversed**.
7. Sort the `Category`, select **Entire View** in the **Fit** tab, and disable **Show Header** on the Y-axis.
8. Rename `Zero Axis` as `Category` by editing the axis, and remove `0` (Tick Marks tab).
9. Rename the worksheet as `Butterfly Chart`.

### 5. Create Interactive Dashboard
1. Click on the **New Dashboard** button in the bottom-left corner of the Tableau window.
2. Select **Floating** windows under **Objects** in Dashboard.
3. Drag all the worksheets (`Map`, `Line Chart`, `Donut Chart`, `Butterfly Chart`) and drop them onto the dashboard.
4. Rearrange all the worksheets neatly.

## Expected Outcome (Visualizations Shown in Manual)
- **Map:** US state choropleth map showing revenue from `₹0.3M` to `₹15.5M` (highest shown: Texas `₹15.5M`, California `₹13.9M`, New York `₹11.4M`).
- **Line Chart:** Monthly revenue trend from `October 2020` (`₹5.3M`) peaking in `December 2020` (`₹57.7M`) and `April 2021` (`₹36.7M`) through `August 2021` (`₹20.5M`).
- **Donut Chart:** Regional revenue share (`South` 38.37%, `Midwest` 26.93%, `West` 17.60%, `Northeast` 17.10%; Total `233,650,194`).
- **Butterfly Chart:** Male vs Female revenue comparison across product categories (`Mobiles & Tablets`, `Appliances`, `Entertainment`, `Others`, `Computing`, `Women's Fashion`, `Men's Fashion`, etc.).
- **Combined Dashboard:** Floating layout combining Map, Line Chart, Donut Chart, and Butterfly Chart.

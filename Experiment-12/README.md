# Experiment 12: GDP Analysis Dashboard in Tableau

## Problem Statement
An economic research team is studying the growth and economic performance of different countries over time. The team has a GDP dataset containing country names, geographical coordinates, and GDP values for multiple years. They want to develop an interactive dashboard to compare countries and identify important economic trends. Using Tableau, perform the following analysis:
- Import the GDP dataset and prepare the data for visualization by ensuring that country names, years, geographical coordinates, and GDP values are correctly formatted.
- Create a symbol map to display countries using latitude and longitude, with country names and GDP values as relevant map attributes.
- Analyze the GDP trend of Belgium from 2005 to 2026 using an appropriate chart and identify the overall trend, and compare the GDP of India, Nepal, Romania, South Asia, and Singapore in 2010 using a suitable comparative visualization.
- Create a visual comparison of Bhutan and Costa Rica to determine how their GDP changes over the given period.
- Examine the GDP values of Mexico, Algeria, Fiji, and Estonia from 2004 to 2006 using an appropriate comparative or relationship-based visualization, and combine the visualizations into an interactive Tableau dashboard using slicers, filters, tooltips, and summary cards, and present the major economic insights obtained from the analysis.

## Technology Used
- Tableau (Tableau Desktop / Tableau Public)

## Required Dataset
- **GDP dataset** *(not included in the lab manual)*
  - Fields referenced: `Country Name`, `Longitude (generated)`, `Latitude (generated)`, and yearly GDP columns (e.g., `2002`–`2016`, `2004`, `2005`, `2006`, `2010`).

## Step-by-Step Procedure

### 1. Symbol Map (Global Countries)
1. Drag `Country Name` to **Columns**, and `Latitude` / `Longitude` to **Rows** / **Columns** (`Longitude (generated)` on Columns, `Latitude (generated)` on Rows).
2. Drag `Country Name` to **Label**.
3. Under **Show Me**, select **Symbol Maps**.
4. Drag `Country Name` to **Color**; from its dropdown, select **Attribute**.

### 2. Bar Graph (Belgium GDP Trend)
1. Drag `Country Name` to **Columns** and fields from `2006` to `2016` to **Rows** (`Measure Values` on Rows, `Measure Names` on Columns).
2. From the dropdown in `Country Name` present in **Columns**, select **Edit Filter**, choose **Belgium** only, and click **OK**.

### 3. Pie Chart (2010 GDP Comparison: India, Nepal, Romania, South Asia, Singapore)
1. Drag `Country Name` to **Columns**; from its dropdown, select **Edit Filter** and choose **India**, **Nepal**, **Romania**, **South Asia**, and **Singapore**.
2. Drag Year (`2010`) to **Rows**.
3. From **Show Me**, select **Pie Chart**.
4. Drag `Country Name` and `2010` to **Label**.

### 4. Bhutan vs Costa Rica Comparison
1. Drag `Country Name` to **Columns**; from its dropdown, select **Edit Filter** and choose **Bhutan** & **Costa Rica**.
2. Drag years from `2008` to `2016` (or `2002` to `2016` as shown in the manual output) by holding the `Shift` key and selecting all at once.

### 5. Circle View (Mexico, Algeria, Fiji, Estonia: 2004–2006)
1. Drag `Country Name` to **Columns**; from its dropdown, select **Edit Filter** and select **Mexico**, **Algeria**, **Fiji**, and **Estonia**, then click **OK**.
2. Drag (Year) `2004`, `2005`, `2006` to **Rows**.
3. From **Show Me**, select **Circle Views**.

### 6. Combine Worksheets into Dashboard
1. Select **Dashboard** (`Dashboard 1`).
2. Change height and width of the dashboard as needed.
3. Change objects from **Tiled** to **Floating**.
4. Drag all the sheets (`Symbol Map`, `Bar Graph`, `Pie Chart`, `Bhutan v/s Costa Rica`, `Circle View`) and rearrange them on the dashboard.

## Expected Outcome (Visualizations Shown in Manual)
- **Symbol Map:** World map with 187 country marks labeled by `Country Name`.
- **Bar Graph (Belgium, 2006–2016):** Values ranging from `$409.8B` (2006) to `$531.1B` (2014) and `$468.0B` (2016).
- **Pie Chart (2010):** South Asia (`$2,042.1B`), India (`$1,656.6B`), Singapore (`$236.4B`), Romania (`$168.0B`), Nepal (`$16.0B`).
- **Bhutan v/s Costa Rica:** Side-by-side yearly bars (`2002`–`2016`) showing Bhutan (`$0.5B` to `$2.2B`) vs Costa Rica (`$16.5B` to `$57.4B`).
- **Circle View (2004–2006):** Comparing Mexico, Algeria, Fiji, and Estonia across `2004`, `2005`, and `2006`.
- **Dashboard 1:** Interactive floating layout combining all five worksheets.

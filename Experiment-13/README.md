# Experiment 13: Amazon Prime Titles Analysis Dashboard in Tableau

## Problem Statement
A streaming media company wants to understand the composition, growth, and geographical distribution of its content library. The analytics team has been provided with an Amazon Prime titles dataset containing information such as content type, release year, genre, country, title, and description. The company wants an interactive dashboard to identify content trends and support content planning decisions. Using Tableau, perform the following analysis:
- Import the Amazon Prime dataset and perform basic data cleaning and transformation, including handling missing values and standardizing relevant fields.
- Analyse the proportion of movies and TV shows using a suitable chart such as a donut chart.
- Examine content trends across release years and content types using an area or line-based visualization.
- Identify the top 10 genres and compare their content counts using a horizontal bar chart and visualize the geographical distribution of shows by country using an appropriate map.
- Enable users to select a title and view its description and related details through an interactive report page or text-based visual and combine the visualizations into an interactive Tableau dashboard using slicers, filters, and summary cards, and present key insights about the streaming content library.

## Technology Used
- Tableau (Tableau Desktop / Tableau Public)

## Required Dataset
- **Amazon Prime titles dataset** (`amazon_prime_titles.csv`, referenced as `amazon_prime_titles` in Tableau output captions) *(not included in the lab manual)*
  - Fields referenced: `Type`, `Title`, `Release Year`, `Show ID`, `Listed In`, `Country`, `Description`.

## Step-by-Step Procedure

### 1. Donut Chart (Movies vs TV Shows)
1. Drag and drop `Type` to **Color**.
2. In the **Marks** section, select **Pie** from the drop-down list instead of Automatic.
3. Drag and drop `Title` to **Size**.
4. Right-click on `Title` in the Marks shelf, click **Measure → Count**, and apply **Quick Table Calculation → Percent of Total**.
5. Hold `Ctrl` and drag `Type` and `Title` from the Marks section onto **Label**.
6. Create a calculated field called `Zero Axis` (value `0`).
7. Drag `Zero Axis` twice to the **Rows** shelf.
8. Under **Marks**, two fields of `Zero Axis` appear. Go to the second one: remove all fields, change color to **white**, decrease its size, and increase the size of the first one.
9. Right-click on the second `Zero Axis` and select **Dual Axis**.
10. Rename the worksheet as `Donut Chart`.

### 2. Area Chart (Content Growth Over Release Years)
1. Drag and drop `Release Year` and `Show ID` to **Columns** and **Rows** shelves respectively.
2. Right-click on `Show ID` in Rows shelf, click **Measure → Count (Distinct)**.
3. In the **Marks** section, select **Area** from the drop-down list instead of Automatic.
4. Drag and drop `Type` to **Color**.
5. Drag and drop `Type` to **Label**.
6. Rename the worksheet as `Area Chart`.

### 3. Horizontal Bar Chart (Top 10 Genres)
1. Drag `Listed In` and `Show ID` to **Rows** and **Columns** shelves respectively.
2. Right-click on `Show ID` and go to **Measure → Count (Distinct)**.
3. Drag `Listed In` to **Filters** and edit it accordingly to get the **Top 10 Genres** and sort them.
4. Drag and drop `Listed In` to **Color**.
5. Drag and drop `Measure Values` to **Label**.
6. Rename the worksheet as `Bar Chart`.

### 4. Geographical Map (Content Distribution by Country)
1. Double-click on `Country`.
2. Drag `Country` to **Filters** and remove `Null` values.
3. Drag `Show ID` to **Text** (or Color/Details).
4. Right-click on `Show ID` and go to **Measure → Count (Distinct)**.
5. Rename the worksheet as `Map`.

### 5. Create Interactive Dashboard
1. Click on the **New Dashboard** button in the bottom-left corner of the Tableau window.
2. Select **Floating** windows under **Objects** in Dashboard.
3. Drag all the worksheets (`Donut Chart`, `Area Chart`, `Bar Chart`, `Map`) and drop them onto the dashboard.
4. Rearrange all the worksheets neatly.

## Expected Outcome (Visualizations Shown in Manual)
- **Donut Chart:** Shows `Movie` (`80.82%`) vs `TV Show` (`19.18%`).
- **Area Chart:** Distinct count of `Show ID` by `Release Year` (`1920`–`2021`), showing rapid growth after 2005 for both Movies and TV Shows.
- **Bar Chart:** Top 10 genres (`Drama` 986.0, `Comedy` 536.0, `Drama, Suspense` 399.0, `Comedy, Drama` 377.0, `Animation, Kids` 356.0, `Documentary` 350.0, `Kids` 334.0, `Action, Drama` 297.0, `Documentary, Special Interest` 296.0, `TV Shows` 263.0).
- **Map:** World choropleth map by `Country` showing distinct count of `Show ID` (range `1` to `253`).
- **Combined Dashboard:** Floating layout combining Donut Chart, Area Chart, Bar Chart, and Map.

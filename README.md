# Data Analytics and Using Open Source Tools Lab (`1BISL307B`)

Complete collection of all 14 experiments from the **Data Analytics and Using Open Source Tools Lab (`1BISL307B`)** manual, covering Python, R (RStudio), Microsoft Power BI, and Tableau.

## Index of Experiments

| No. | Exact Experiment Title / Objective | Technology Used | Folder |
| :---: | :--- | :---: | :--- |
| 01 | Develop a Python program to read a CSV dataset into a Pandas DataFrame, handle missing values, compute summary statistics using NumPy, and generate appropriate visualizations using Matplotlib | Python | [Experiment-01](./Experiment-01/) |
| 02 | Design a Python program using the SMS Spam Collection dataset to preprocess text messages, perform feature extraction using Bag-of-Words and TF-IDF techniques, and conduct basic natural language analysis to identify frequently occurring terms and message patterns | Python | [Experiment-02](./Experiment-02/) |
| 03 | Build a Python-based time series analysis and forecasting system that loads and visualizes a time series dataset to identify trends, seasonality, and patterns, handles missing values and performs resampling operations, and generates forecasts using moving average or exponential smoothing | Python | [Experiment-03](./Experiment-03/) |
| 04 | Design and implement a data processing system to read, parse, and analyze datasets in CSV, ARFF, JSON, and XML formats, evaluate and compare their structural and storage characteristics, extract relevant information from ARFF and XML datasets, and transform CSV data into equivalent JSON and XML representations | Python | [Experiment-04](./Experiment-04/) |
| 05 | Design and analyze an R program that utilizes probability distribution functions to calculate probabilities, generate distribution plots, and interpret statistical outcomes | R | [Experiment-05](./Experiment-05/) |
| 06 | Simple Linear Regression using `mtcars`: predict `mpg` based on `wt`, visualize with a scatter plot and regression line, interpret slope/intercept, and evaluate R-squared | R | [Experiment-06](./Experiment-06/) |
| 07 | Statistical Analysis and K-Means Clustering using the built-in `iris` dataset: compute mean, median, mode, and standard deviation, cluster flowers, and visualize clusters | R | [Experiment-07](./Experiment-07/) |
| 08 | Cartographic Visualization using geographical datasets in R: import and visualize global countries, Indian states, and Indian districts | R | [Experiment-08](./Experiment-08/) |
| 09 | Wine Quality Dataset – Interactive Power BI Dashboard | Power BI | [Experiment-09](./Experiment-09/) |
| 10 | Pima Indians Diabetes Dataset – Interactive Power BI Dashboard | Power BI | [Experiment-10](./Experiment-10/) |
| 11 | Email Data Analysis (EDA) – Interactive Power BI Dashboard | Power BI | [Experiment-11](./Experiment-11/) |
| 12 | GDP Dataset Analysis – Interactive Tableau Dashboard | Tableau | [Experiment-12](./Experiment-12/) |
| 13 | Amazon Prime Titles Dataset Analysis – Interactive Tableau Dashboard | Tableau | [Experiment-13](./Experiment-13/) |
| 14 | Retail Sales Performance Analysis – Interactive Tableau Dashboard | Tableau | [Experiment-14](./Experiment-14/) |

---

## Tools & Getting Started (From the Lab Manual)

### 1. Python
- **Check installation:** `python3 --version`
- **Run a program:** Navigate to the folder containing the program and required dataset, then execute:
  ```bash
  python3 Program.py
  ```

### 2. RStudio (R)
1. Open RStudio and select `File → New File → R Script` (or open `Program.R`).
2. Select the required code and click **Run**.
3. View textual results in the **Console** and plots in the **Plots** pane.

### 3. Microsoft Power BI Desktop
1. Select `Home → Get Data → Text/CSV` and load the CSV dataset.
2. Clean/transform data via `Home → Transform Data`, then click `Close & Apply`.
3. Build charts, KPI cards, and slicers on the report canvas.

### 4. Tableau (Desktop / Public)
1. Select `Connect → To a File → Text File` and open the dataset.
2. Build individual worksheets by dragging fields to **Rows**, **Columns**, and **Marks** (or using **Show Me**).
3. Combine worksheets into an interactive **Dashboard**.

| Feature | Power BI | Tableau |
| :--- | :--- | :--- |
| **Developer** | Microsoft | Salesforce |
| **Main Use** | Business intelligence and dashboards | Data visualization and exploration |
| **Interface** | Drag-and-drop | Drag-and-drop |
| **Data Preparation** | Power Query | Built-in data preparation |
| **Visualizations** | Charts, maps, cards, slicers, etc. | Charts, maps, tables, filters, etc. |
| **Best Suited For** | Reports, KPIs, and interactive dashboards | Visual analysis and interactive dashboards |

> **Note on Datasets:** External CSV/JSON/ARFF/XML datasets referenced in the manual (such as `student_data.csv`, `spam.csv`, `sales.csv`, `students.*`, `winequality.csv`, `diabetes.csv`, `emails.csv`, GDP, Amazon Prime titles, and Sales datasets) are not bundled with the lab manual. Each experiment's `README.md` specifies the required dataset filename and expected fields.

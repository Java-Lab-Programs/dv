# Experiment 11: Email Data Analysis (EDA) Dashboard in Power BI

## Problem Statement
An organization wants to understand how employees use email for internal communication and identify patterns in message activity. The analytics team has been provided with an exported email dataset containing information such as senders, recipients, dates, times, subjects, and message details. Using Power BI, develop an interactive Exploratory Data Analysis dashboard to perform the following:
- Import the email dataset and perform data transformation and cleaning, including handling missing or inconsistent values.
- Build a suitable data model and analyse sender activity, message volume, and communication patterns.
- Examine temporal trends such as daily, weekly, or monthly email activity and identify periods of high or low communication.
- Create interactive visualizations using bar charts, line charts, tables, cards, slicers, and filters to explore the email data.
- Identify key communication patterns and summarize the findings in a brief analytical report, highlighting useful insights for improving organizational communication.

## Technology Used
- Microsoft Power BI Desktop

## Required Dataset
- **`emails.csv`** *(not included in the lab manual)*
  - Fields referenced: `Date`, `Time`, `Sender`, `Recipient`, `Category`, `Subject`, `MessageLength`.

## Step-by-Step Procedure

### Step 1: Import the Dataset
1. Open Power BI Desktop.
2. Click **Home → Get Data → Text/CSV**.
3. Select `emails.csv`.
4. Click **Load**.

### Step 2: Clean the Dataset
1. Click **Home → Transform Data**.
2. Check that:
   - `Date` is **Date**
   - `Time` is **Time**
   - `Sender` and `Recipient` are **Text**
   - `MessageLength` is **Whole Number**
3. Check for blank values.
4. If duplicate records exist, select **Remove Rows → Remove Duplicates**.
5. Click **Close & Apply**.

### Step 3: Create Sender Activity Chart
1. Select **Clustered Bar Chart**.
2. Drag `Sender` to the **Y-axis**.
3. Drag `Sender` to **X-axis/Values** and set it to **Count**.
4. Set the title to: `Emails by Sender`.
   - *Purpose:* Shows which senders sent the most emails.

### Step 4: Create Email Activity Over Time
1. Select **Line Chart**.
2. Drag `Date` to the **X-axis**.
3. Drag `Date` again to **Y-axis/Values** and set it to **Count**.
4. Set the title to: `Email Activity Over Time`.
   - *Purpose:* Shows how email activity changes over time.

### Step 5: Create Recipient Activity Chart
1. Select **Clustered Bar Chart**.
2. Drag `Recipient` to the **Y-axis**.
3. Drag `Recipient` to **X-axis/Values** and set it to **Count**.
4. Set the title to: `Emails by Recipient`.

### Step 6: Create Message Length Distribution
1. Select `MessageLength` in the **Data** pane.
2. Select **New Group → Bin** and set a suitable bin size.
3. Select a **Column Chart**.
4. Drag the message-length bins to the **X-axis**.
5. Drag `MessageLength` to **Values** and select **Count**.
6. Set the title to: `Message Length Distribution`.

### Step 7: Create Sender–Recipient Communication Chart
1. Select a **Matrix** visual.
2. Drag `Sender` to **Rows**.
3. Drag `Recipient` to **Columns**.
4. Drag `Subject` to **Values** and set it to **Count**.
   - *Purpose:* Shows how frequently different senders communicate with different recipients.

### Step 8: Add Summary Cards
Create four **Card** visuals across the top of the dashboard:
- **Card 1 — Total Emails:** Drag `Sender`, select **Count**, Title: `Total Emails`.
- **Card 2 — Unique Senders:** Drag `Sender`, select **Distinct Count**, Title: `Unique Senders`.
- **Card 3 — Unique Recipients:** Drag `Recipient`, select **Distinct Count**, Title: `Unique Recipients`.
- **Card 4 — Average Message Length:** Drag `MessageLength`, select **Average**, Title: `Average Message Length`.

### Step 9: Add Slicers
Create three slicers:
- **Date Slicer:** Select **Slicer**, drag `Date` into the Field area.
- **Sender Slicer:** Select another **Slicer**, drag `Sender` into the Field area.
- **Recipient Slicer:** Select another **Slicer**, drag `Recipient` into the Field area.
- Users can select a date, sender, or recipient and see the dashboard update dynamically.

### Step 10: Arrange the Dashboard
Organize all visuals, cards, and slicers cleanly on the report canvas.

## Expected Outcome (Dashboard Outputs in Manual)
- **Output 1 — Email Communication Analysis Dashboard:**
  - KPI Cards: Total Emails (`120`), Unique Senders (`12`), Unique Recipients (`20`), Avg Message Length (`229`), Total Days (`31`).
  - Charts: Emails by Sender, Email Activity Over Time, Emails by Recipient, Email Category Distribution (donut chart: Work, Project, Meeting, Personal, Others), Message Length Distribution, Average Message Length by Category, plus slicers (`Date`, `Sender`, `Recipient`, `Category`).
- **Output 2 — Email Communication Analysis Dashboard:**
  - Charts: Emails by Category Over Time (stacked column chart), Emails by Time of Day, Average Message Length by Time of Day, Top 10 Sender–Recipient Pairs table, and Email Activity Heatmap (Day vs Hour).

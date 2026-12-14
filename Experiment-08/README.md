# Experiment 08

## Problem Statement
A data analyst is developing a geographical dashboard to present information about countries and different administrative regions in India. The objective is to use maps to visualize geographical patterns and compare data across countries, states, and districts. Using suitable geographical datasets in R, perform the following:
- Import and prepare geographical datasets representing global countries, Indian states, and Indian districts.
- Create appropriate cartographic maps to visualize the selected data for each geographical level.
- Use suitable labels, legends, scales, and map projections to improve the readability of the visualizations.
- Compare the geographical patterns observed across countries, states, and districts and interpret the results.
- Provide a brief conclusion on how cartographic visualization supports geographical data analysis and decision-making.

## Technology Used
- R (RStudio)
- Packages: `sf`, `ggplot2`, `rnaturalearth`, `geodata`

## Required Datasets & Notes
- Global countries boundaries via `rnaturalearth::ne_countries(scale="medium", returnclass="sf")`.
- Indian states (`level=1`) and Indian districts (`level=2`) via `geodata::gadm("IND", ...)`.
- **Manual Note:** The packages need to be installed only once. The `gadm()` function downloads the required India administrative boundary data when the program is executed, so an **active internet connection is required**.

## Source Code
See [Program.R](./Program.R).

## How to Run (RStudio)
1. Install required packages once if not already installed:
   ```r
   install.packages(c("sf", "ggplot2", "rnaturalearth", "rnaturalearthdata", "geodata"))
   ```
2. Open `Program.R` in RStudio and click **Run** (ensure an active internet connection for `gadm()`).

## Expected Outcome
Three cartographic maps generated in the **Plots** pane:
1. **World Map** (`world["name"]`)
2. **Indian States** (`india["NAME_1"]`)
3. **Indian Districts** (`districts["NAME_2"]`)

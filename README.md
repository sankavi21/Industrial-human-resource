# Workers Population Dashboard (2011 Census - Tamil Nadu)

---

## Objective
- Visualize workers population across industries and geographies
- Provide business insights using interactive filters and charts

---

## Data Loading & Cleaning
- Reads merged census data from CSV
- Renames columns for clarity
- Drops rows with missing industry information

---

## Feature Engineering
- Categorizes industries into groups (Agriculture, Poultry, Retail, Manufacturing, Other)
- Adds a new column: `Industry_Group`

---

## Interactive Sidebar Filters
- Users select:
  - Industry Group
  - Geography (State/Region)
- Filters data accordingly

---

## Key Metrics
- Displays:
  - Total Workers
  - Male Workers
  - Female Workers
- Uses Streamlit’s metric component for quick stats

---

## Business Insights
- Highlights top industry for the selection
- Compares male vs female worker counts
- Shows warnings if no data is available

---

## Visualizations
- Bar Chart: Top 10 industries by worker population
- Pie Chart: Male vs Female worker distribution
- Data Table: Shows filtered data

---

## Technologies Used
- Python
- Streamlit (for dashboard UI)
- Plotly (for interactive charts)
- Pandas (for data manipulation)


## Conclusion
- Enables data-driven business decisions
- Easy to use and extend for other datasets

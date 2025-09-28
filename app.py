# --- Merge all CSVs in 'data' folder into one file ---
import os
import pandas as pd

folder = "data"
all_data = []
for file in os.listdir(folder):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)
        print("Reading:", path)
        df = pd.read_csv(path, encoding="latin1")
        all_data.append(df)
if all_data:
    merged_df = pd.concat(all_data, ignore_index=True)
    merged_df.to_csv("merged_workers_2011.csv", index=False)
    print("✅ All CSV files merged into merged_workers_2011.csv")
# app.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Workers Population Dashboard (2011 Census - Tamil Nadu)")

# Load data
df = pd.read_csv("merged_workers_2011.csv")

st.write("### Preview of Data")
st.dataframe(df.head())

# Data Cleaning
# Rename columns for easy understanding
df.rename(columns={
    'NIC Name': 'Industry',
    'Main Workers - Total -  Persons': 'Total_Workers',
    'Main Workers - Total - Males': 'Male_Workers',
    'Main Workers - Total - Females': 'Female_Workers',
    'India/States': 'Geography'
}, inplace=True, errors='ignore')

# Drop rows with missing industries
df = df.dropna(subset=['Industry'])

# Feature Engineering (Simple NLP-like Categorization)
def categorize(industry):
    name = industry.lower()
    if "agri" in name or "crop" in name:
        return "Agriculture"
    elif "poultry" in name or "animal" in name:
        return "Poultry"
    elif "retail" in name or "trade" in name or "shop" in name:
        return "Retail"
    elif "manuf" in name or "factory" in name:
        return "Manufacturing"
    else:
        return "Other"

df["Industry_Group"] = df["Industry"].apply(categorize)

# Sidebar Filters
industry_choice = st.sidebar.selectbox("Choose Industry Group", df["Industry_Group"].unique())
geo_choice = st.sidebar.selectbox("Choose Geography", df["Geography"].unique())

filtered = df[(df["Industry_Group"] == industry_choice) & (df["Geography"] == geo_choice)]

# --- Key Metrics Section ---
total_workers = filtered['Total_Workers'].sum() if 'Total_Workers' in filtered.columns else 0
male_workers = filtered['Male_Workers'].sum() if 'Male_Workers' in filtered.columns else 0
female_workers = filtered['Female_Workers'].sum() if 'Female_Workers' in filtered.columns else 0

col1, col2, col3 = st.columns(3)
col1.metric("Total Workers", f"{total_workers:,}")
col2.metric("Male Workers", f"{male_workers:,}")
col3.metric("Female Workers", f"{female_workers:,}")

# --- Business Facts & Insights ---
st.markdown("#### Business Facts & Insights")
if total_workers > 0:
    top_industry = filtered.sort_values('Total_Workers', ascending=False).iloc[0]['Industry'] if not filtered.empty else None
    st.info(f"**Top Industry:** {top_industry}")
    if male_workers > female_workers:
        st.success("There are more male workers than female workers in this selection.")
    elif female_workers > male_workers:
        st.success("There are more female workers than male workers in this selection.")
    else:
        st.success("Male and female workers are equal in this selection.")
else:
    st.warning("No data available for the selected filters.")

# Charts
st.write(f"### Analysis for {industry_choice} - {geo_choice}")

# Bar Chart: Top Industries
fig1 = px.bar(filtered.head(10),
              x="Industry", y="Total_Workers",
              title="Top 10 Industries by Worker Population")
st.plotly_chart(fig1)

# Pie Chart: Male vs Female
if "Male_Workers" in filtered.columns and "Female_Workers" in filtered.columns:
    totals = {
        "Male": filtered["Male_Workers"].sum(),
        "Female": filtered["Female_Workers"].sum()
    # --- Merge all CSVs in 'data' folder into one file ---

    # --- Merge all CSVs in 'data' folder into one file ---
    }
    fig2 = px.pie(names=totals.keys(), values=totals.values(),
                  title="Male vs Female Worker Distribution")
    st.plotly_chart(fig2)

# Data Table
st.write("### Data Table")
st.dataframe(filtered[["Industry", "Total_Workers", "Male_Workers", "Female_Workers"]].head(20))

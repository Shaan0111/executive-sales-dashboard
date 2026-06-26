import streamlit as st
import pandas as pd

# ------------------------------------------------
# Page Configuration
# ------------------------------------------------
st.set_page_config(
    page_title="Executive Sales Dashboard",
    layout="wide"
)

# ------------------------------------------------
# Sample Data
# ------------------------------------------------
sales_data = pd.DataFrame({
    "Region": ["North", "South", "East", "West",
               "North", "South", "East", "West"],

    "Product": ["Laptop", "Laptop", "Laptop", "Laptop",
                "Phone", "Phone", "Phone", "Phone"],

    "Revenue": [120000, 90000, 150000, 100000,
                80000, 70000, 110000, 95000],

    "Profit": [30000, 22000, 40000, 28000,
               18000, 15000, 25000, 20000],

    "Orders": [400, 320, 500, 420,
               600, 550, 700, 650]
})

# ------------------------------------------------
# Title
# ------------------------------------------------
st.title("Executive Sales Performance Dashboard")

st.markdown(
    "Analyze sales performance across products and regions."
)

# ------------------------------------------------
# Sidebar Filters
# ------------------------------------------------
st.sidebar.header("Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sales_data["Region"].unique(),
    default=sales_data["Region"].unique()
)

selected_product = st.sidebar.multiselect(
    "Select Product",
    options=sales_data["Product"].unique(),
    default=sales_data["Product"].unique()
)

# ------------------------------------------------
# Filter Data
# ------------------------------------------------
filtered_df = sales_data[
    (sales_data["Region"].isin(selected_region)) &
    (sales_data["Product"].isin(selected_product))
]

# ------------------------------------------------
# KPI Section
# ------------------------------------------------
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Orders"].sum()

profit_margin = (total_profit / total_revenue) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Revenue", f"${total_revenue:,.0f}")
col2.metric("Profit", f"${total_profit:,.0f}")
col3.metric("Orders", f"{total_orders:,}")
col4.metric("Profit Margin", f"{profit_margin:.1f}%")

# ------------------------------------------------
# Executive Insight
# ------------------------------------------------
st.subheader("Business Insights")

top_region = (
    filtered_df.groupby("Region")["Revenue"]
    .sum()
    .idxmax()
)

top_product = (
    filtered_df.groupby("Product")["Revenue"]
    .sum()
    .idxmax()
)

st.info(
    f"Highest revenue region: {top_region} | "
    f"Top performing product: {top_product}"
)

# ------------------------------------------------
# Chart Selection
# ------------------------------------------------
st.subheader("Interactive Analysis")

chart_option = st.selectbox(
    "Choose Analysis",
    [
        "Revenue by Region",
        "Profit by Product",
        "Orders by Region"
    ]
)

if chart_option == "Revenue by Region":

    chart_data = (
        filtered_df.groupby("Region")["Revenue"]
        .sum()
    )

    st.bar_chart(chart_data)

elif chart_option == "Profit by Product":

    chart_data = (
        filtered_df.groupby("Product")["Profit"]
        .sum()
    )

    st.line_chart(chart_data)

elif chart_option == "Orders by Region":

    chart_data = (
        filtered_df.groupby("Region")["Orders"]
        .sum()
    )

    st.area_chart(chart_data)

# ------------------------------------------------
# Detailed Data
# ------------------------------------------------
st.subheader("Detailed Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ------------------------------------------------
# Summary Statistics
# ------------------------------------------------
with st.expander("View Summary Statistics"):
    st.dataframe(filtered_df.describe())

# ------------------------------------------------
# Download Data
# ------------------------------------------------
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Data as CSV",
    data=csv,
    file_name="sales_data.csv",
    mime="text/csv"
)

# ------------------------------------------------
# Feedback
# ------------------------------------------------
st.subheader("Stakeholder Feedback")

feedback = st.text_area(
    "Enter comments or recommendations"
)

if st.button("Submit Feedback"):
    st.success("Feedback submitted successfully.")
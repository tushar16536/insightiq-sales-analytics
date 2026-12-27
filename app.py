import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="InsightIQ Dashboard", layout="wide")
st.title("InsightIQ: Sales Analytics Prototype (Week 1)")

# Load dataset
df = pd.read_csv("sales_data.csv", encoding="latin1")
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed", dayfirst=True, errors="coerce"
)
df = df.dropna(subset=["Order Date"])

# KPI Row
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${df['Sales'].sum():,.2f}")
col2.metric("Total Orders", f"{df['Order ID'].nunique():,}")
col3.metric("Total Customers", f"{df['Customer ID'].nunique():,}")

st.divider()

# Chart 1: Monthly Sales Trend
st.subheader("Monthly Sales Trend")
monthly_sales = df.set_index("Order Date").resample("ME")["Sales"].sum()
fig1, ax1 = plt.subplots(figsize=(10, 4))
ax1.plot(monthly_sales.index, monthly_sales.values, marker="o")
ax1.set_ylabel("Sales")
st.pyplot(fig1)

# Charts 2 & 3 side by side
c1, c2 = st.columns(2)

with c1:
    st.subheader("Sales by Category")
    cat_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    fig2, ax2 = plt.subplots()
    cat_sales.plot(kind="bar", ax=ax2, color="teal")
    ax2.set_ylabel("Sales")
    st.pyplot(fig2)

with c2:
    st.subheader("Sales by Region")
    reg_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    fig3, ax3 = plt.subplots()
    reg_sales.plot(kind="bar", ax=ax3, color="coral")
    ax3.set_ylabel("Sales")
    st.pyplot(fig3)

# Quick Insights
st.subheader("Key Observations")
st.write("- Sales show clear seasonal variation across months.")
st.write(f"- Top-performing category: **{cat_sales.index[0]}**")
st.write(f"- Top-performing region: **{reg_sales.index[0]}**")

import streamlit as st
import pandas as pd
import numpy as np
import datetime
import os

st.set_page_config(page_title="Multi-School Inventory Dashboard", layout="wide")
st.title("School Store Sales & Inventory Dashboard")

# Step 1: School/Store Selection
st.sidebar.header("Step 1: Enter Your Store ID")
store_id = st.sidebar.text_input("Enter your School Store ID (e.g., LHS01)", max_chars=10)

# File paths
if store_id:
    inventory_path = f"inventory_{store_id}.csv"
    sales_path = f"sales_{store_id}.csv"
else:
    st.warning("Please enter a Store ID to continue.")
    st.stop()

# Step 2: Upload Sales File
st.sidebar.header("Step 2: Upload Sales Data (optional)")
uploaded_file = st.sidebar.file_uploader("Upload CSV sales file", type=["csv"])

# Load or create sales data
if uploaded_file is not None:
    sales_data = pd.read_csv(uploaded_file)
    sales_data.to_csv(sales_path, index=False)
elif os.path.exists(sales_path):
    sales_data = pd.read_csv(sales_path)
else:
    sales_data = pd.DataFrame(columns=["Date", "SKU", "Quantity Sold"])
    sales_data.to_csv(sales_path, index=False)

# Load or initialize inventory data
if os.path.exists(inventory_path):
    inventory = pd.read_csv(inventory_path)
else:
    inventory = pd.DataFrame({
        "Product": ["Notebook", "T-Shirt", "Water Bottle", "Pencil Pack", "Stickers"],
        "SKU": ["NB001", "TS001", "WB001", "PP001", "SK001"],
        "Current Stock": [40, 25, 15, 50, 100],
        "Reorder Threshold": [20, 10, 10, 20, 30],
        "Reorder Quantity": [30, 20, 25, 40, 50],
        "Price": [2.50, 10.00, 5.00, 3.00, 1.00]
    })
    inventory.to_csv(inventory_path, index=False)

# Update inventory
for sku in sales_data["SKU"].unique():
    total_sold = sales_data[sales_data["SKU"] == sku]["Quantity Sold"].sum()
    inventory.loc[inventory["SKU"] == sku, "Current Stock"] -= total_sold

inventory["Reorder Needed"] = inventory["Current Stock"] <= inventory["Reorder Threshold"]

# Inventory Dashboard
st.header("Inventory Status")
st.dataframe(inventory.style.applymap(
    lambda x: "background-color: #ffcccc" if isinstance(x, (int, float)) and x < 10 else "",
    subset=["Current Stock"]
))

# Reorder Suggestions
st.subheader("Reorder Suggestions")
reorders = inventory[inventory["Reorder Needed"]]
if not reorders.empty:
    st.table(reorders[["Product", "SKU", "Current Stock", "Reorder Quantity"]])
else:
    st.success("No items need restocking right now.")

# Sales Overview
st.subheader("Daily Sales Overview")
if not sales_data.empty:
    sales_by_day = sales_data.groupby("Date")["Quantity Sold"].sum().reset_index()
    st.line_chart(sales_by_day.rename(columns={"Date": "index"}).set_index("index"))

# Top Sellers
st.subheader("Top-Selling Products")
top_sellers = sales_data.groupby("SKU")["Quantity Sold"].sum().reset_index()
top_sellers = top_sellers.merge(inventory[["SKU", "Product"]], on="SKU", how="left")
top_sellers = top_sellers.sort_values("Quantity Sold", ascending=False)
st.table(top_sellers.head(5))

# Revenue
st.subheader("Estimated Revenue")
revenue_df = sales_data.groupby("SKU")["Quantity Sold"].sum().reset_index()
revenue_df = revenue_df.merge(inventory[["SKU", "Product", "Price"]], on="SKU", how="left")
revenue_df["Revenue"] = revenue_df["Quantity Sold"] * revenue_df["Price"]
total_revenue = revenue_df["Revenue"].sum()
st.metric(label="Total Revenue", value=f"${total_revenue:,.2f}")

# Save Updated Inventory
inventory.to_csv(inventory_path, index=False)
csv_download = inventory.to_csv(index=False).encode("utf-8")
st.download_button("Download Updated Inventory CSV", csv_download, file_name=f"Inventory_{store_id}.csv", mime="text/csv")
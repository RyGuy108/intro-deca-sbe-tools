import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="Inventory & Sales Forecasting Tool", layout="centered")
st.title("Inventory Restock & Sales Forecast Assistant")

st.markdown("Upload your sales data to project future sales trends and get smart restocking suggestions.")

# Upload sales CSV
st.header("Upload Sales History CSV")
uploaded_file = st.file_uploader("Your CSV must include columns: Date, SKU, Quantity Sold", type="csv")

# If file uploaded, process data
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df["Date"] = pd.to_datetime(df["Date"])
    df["Week"] = df["Date"].dt.to_period("W").apply(lambda r: r.start_time)
    sku_list = df["SKU"].unique()

    st.success(f"Loaded {len(df)} records with {len(sku_list)} unique products.")

    # Sales over time
    st.subheader("Weekly Sales Trends")
    trend_df = df.groupby(["Week", "SKU"])["Quantity Sold"].sum().reset_index()
    selected_sku = st.selectbox("Select a product (SKU) to forecast:", sku_list)
    sku_sales = trend_df[trend_df["SKU"] == selected_sku]
    st.line_chart(sku_sales.set_index("Week")["Quantity Sold"])

    # Simple forecast (mean of last 4 weeks)
    st.subheader("Forecast & Restock Suggestion")
    recent = sku_sales.tail(4)
    avg_sales = recent["Quantity Sold"].mean()
    suggested_restock = int(avg_sales * 1.5)

    st.markdown(f"**Avg Weekly Sales (last 4 weeks):** `{avg_sales:.2f}` units")
    st.markdown(f"**Suggested Restock Amount (1.5x buffer):** `{suggested_restock}` units")

    # Optional: Inventory input
    current_stock = st.number_input("Current Inventory for this SKU:", min_value=0)
    weeks_covered = current_stock / avg_sales if avg_sales > 0 else 0
    st.markdown(f"**Estimated Weeks of Coverage:** `{weeks_covered:.1f}` weeks")

    if weeks_covered < 2:
        st.warning("Inventory running low. Consider reordering soon.")
    else:
        st.success("Stock level looks safe for now.")

else:
    st.info("Please upload your CSV file to begin.")
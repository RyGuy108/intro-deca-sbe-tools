import streamlit as st
import pandas as pd

st.set_page_config(page_title="P&L Statement Generator", layout="centered")
st.title("Simple Profit & Loss (P&L) Statement Generator")

st.markdown("Enter your revenue and expense details to instantly calculate your business profit or loss.")

# Section 1: Revenue Input
st.header("💰 Revenue")
num_revenue_streams = st.number_input("How many revenue sources do you have?", min_value=1, max_value=10, step=1)
revenue_data = []

for i in range(int(num_revenue_streams)):
    name = st.text_input(f"Revenue Source {i+1} Name:", key=f"rev_name_{i}")
    amount = st.number_input(f"Amount for {name} ($):", key=f"rev_amt_{i}", min_value=0.0)
    revenue_data.append((name, amount))

# Section 2: Expense Input
st.header("Expenses")
num_expense_categories = st.number_input("How many expense categories?", min_value=1, max_value=10, step=1)
expense_data = []

for j in range(int(num_expense_categories)):
    name = st.text_input(f"Expense Category {j+1} Name:", key=f"exp_name_{j}")
    amount = st.number_input(f"Amount for {name} ($):", key=f"exp_amt_{j}", min_value=0.0)
    expense_data.append((name, amount))

# Section 3: Summary and Output
st.header("P&L Summary")

# Convert to DataFrames
revenue_df = pd.DataFrame(revenue_data, columns=["Revenue Source", "Amount"])
expense_df = pd.DataFrame(expense_data, columns=["Expense Category", "Amount"])

total_revenue = revenue_df["Amount"].sum()
total_expense = expense_df["Amount"].sum()
net_profit = total_revenue - total_expense

st.subheader("Revenue Breakdown")
st.table(revenue_df)

st.subheader("Expense Breakdown")
st.table(expense_df)

st.markdown("---")
st.metric(label="Total Revenue", value=f"${total_revenue:,.2f}")
st.metric(label="Total Expenses", value=f"${total_expense:,.2f}")
st.metric(label="Net Profit / Loss", value=f"${net_profit:,.2f}")

if net_profit < 0:
    st.error("You're running a loss. Time to cut expenses or boost revenue.")
elif net_profit == 0:
    st.warning("You're breaking even. Consider strategies to grow your margin.")
else:
    st.success("You're making a profit! Keep up the great work.")

# Optional: Download P&L report
st.markdown("### Download Your Report")
pnl_df = pd.DataFrame({
    "Category": ["Total Revenue", "Total Expenses", "Net Profit"],
    "Amount": [total_revenue, total_expense, net_profit]
})
csv = pnl_df.to_csv(index=False).encode("utf-8")
st.download_button("Download Summary as CSV", csv, file_name="profit_loss_statement.csv", mime="text/csv")
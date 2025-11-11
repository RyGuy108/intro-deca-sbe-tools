import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Budget Planning Tool", layout="centered")
st.title("Monthly Budget Planner for Students")

st.markdown("Use this tool to estimate and manage your monthly income and expenses. Track where your money goes and identify ways to save.")

# Section 1: Monthly Income
st.header("1. Monthly Income")
income = st.number_input("Enter your total monthly income ($):", min_value=0.0, format="%.2f")

# Section 2: Expenses
st.header("2. Enter Monthly Expenses by Category")
categories = ["Housing", "Transportation", "Food", "School Supplies", "Clothing", "Entertainment", "Savings", "Other"]
expenses = {}

for cat in categories:
    expenses[cat] = st.number_input(f"{cat} ($):", min_value=0.0, format="%.2f")

# Convert to DataFrame
df = pd.DataFrame(list(expenses.items()), columns=["Category", "Amount"])
df["% of Income"] = (df["Amount"] / income * 100).round(2) if income > 0 else 0

# Section 3: Summary
st.header("Budget Summary")
total_expenses = df["Amount"].sum()
remaining = income - total_expenses
remaining_percent = (remaining / income * 100).round(2) if income > 0 else 0

st.subheader("Expense Breakdown Table")
st.dataframe(df)

st.subheader("Visual Chart")
st.bar_chart(df.set_index("Category")["Amount"])

# Section 4: Results
st.markdown("### 💰 Monthly Summary")
st.write(f"**Total Income:** ${income:,.2f}")
st.write(f"**Total Expenses:** ${total_expenses:,.2f}")
st.write(f"**Remaining Balance:** ${remaining:,.2f} ({remaining_percent:.2f}%)")

if remaining < 0:
    st.error("You are overspending! Time to cut back.")
elif remaining == 0:
    st.warning("You're breaking even. No room for savings.")
else:
    st.success("Great job! You're saving money this month.")

# Section 5: Download
csv = df.to_csv(index=False).encode("utf-8")
st.download_button("Download Budget as CSV", csv, file_name="student_budget.csv", mime="text/csv")
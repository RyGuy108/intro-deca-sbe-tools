import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="Savings Goal Tracker", layout="centered")
st.title("Savings Goal Tracker")

st.markdown("Track your progress toward one or more savings goals. Ideal for students saving for trips, gadgets, or emergencies.")

# Section 1: Set a New Goal
st.header("Add a New Savings Goal")

with st.form("goal_form", clear_on_submit=True):
    goal_name = st.text_input("Goal Name (e.g., New Laptop)")
    goal_amount = st.number_input("Target Amount ($):", min_value=1.0, format="%.2f")
    current_saved = st.number_input("Amount Already Saved ($):", min_value=0.0, format="%.2f")
    deadline = st.date_input("Target Date", value=datetime.date.today() + datetime.timedelta(days=90))
    submitted = st.form_submit_button("Add Goal")

    if submitted and goal_name:
        new_row = pd.DataFrame([{
            "Goal": goal_name,
            "Target Amount": goal_amount,
            "Saved": current_saved,
            "Deadline": deadline,
            "Remaining": goal_amount - current_saved,
            "Progress %": round((current_saved / goal_amount) * 100, 2)
        }])
        try:
            existing = pd.read_csv("savings_goals.csv")
            combined = pd.concat([existing, new_row], ignore_index=True)
        except FileNotFoundError:
            combined = new_row
        combined.to_csv("savings_goals.csv", index=False)
        st.success(f"Added goal: {goal_name}")

# Section 2: Show All Goals
st.header("📊 Your Savings Goals")
try:
    goals_df = pd.read_csv("savings_goals.csv")
    st.dataframe(goals_df)

    st.subheader("Progress Chart")
    st.bar_chart(goals_df.set_index("Goal")["Progress %"])

    st.subheader("Download Your Goals")
    csv_data = goals_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV", data=csv_data, file_name="savings_goals.csv", mime="text/csv")

except FileNotFoundError:
    st.info("No goals yet. Add one using the form above!")
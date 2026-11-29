import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, date

st.set_page_config(
    page_title="Smart Water Monitoring",
    page_icon="💧",
    layout="wide"
)

DATA_FILE = "water_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

if "records" not in st.session_state:
    st.session_state.records = load_data()

st.title("💧 Smart Water Monitoring System")
st.write("Monitor water usage and reduce water wastage.")

st.sidebar.header("Water Settings")

daily_limit = st.sidebar.number_input(
    "Daily Water Limit (Litres)",
    min_value=100,
    value=1000
)

st.sidebar.info("Save Water, Save Life!")

st.header("📊 Water Monitoring Dashboard")

col1, col2, col3 = st.columns(3)

water_used = st.number_input(
    "Enter Water Used Today (Litres)",
    min_value=0,
    value=450
)

remaining = daily_limit - water_used

col1.metric("Daily Water Limit", f"{daily_limit} L")
col2.metric("Water Used", f"{water_used} L")
col3.metric("Remaining Water", f"{remaining} L")

if water_used > daily_limit:
    st.error("Warning! Daily water limit exceeded.")
elif water_used == daily_limit:
    st.warning("Daily water limit reached.")
else:
    st.success("Water usage is within the daily limit.")

st.divider()

st.header("🚨 Water Leakage Detection")

flow_rate = st.number_input(
    "Current Water Flow (Litres/Minute)",
    min_value=0.0,
    value=5.0
)

normal_flow = st.number_input(
    "Normal Water Flow (Litres/Minute)",
    min_value=0.0,
    value=5.0
)

if flow_rate > normal_flow * 1.5:
    st.error("Possible leakage detected!")
elif flow_rate > 0:
    st.success("Water flow is normal.")
else:
    st.info("No water flow detected.")

st.divider()

st.header("⚠️ Water Wastage Alert")

if water_used > daily_limit:
    st.warning("High water consumption! Please reduce usage.")
elif water_used > daily_limit * 0.8:
    st.warning("You have used more than 80% of your daily limit.")
else:
    st.success("Good! You are saving water.")

st.divider()

st.header("💾 Save Daily Water Record")

if st.button("Save Water Record"):
    record = {
        "date": str(date.today()),
        "water_used": water_used,
        "daily_limit": daily_limit,
        "flow_rate": flow_rate
    }

    st.session_state.records.append(record)
    save_data(st.session_state.records)

    st.success("Water record saved successfully!")

st.divider()

st.header("📅 Daily Water Usage History")

if st.session_state.records:
    history = pd.DataFrame(st.session_state.records)

    st.dataframe(history, use_container_width=True)

    st.subheader("Water Usage Chart")
    st.bar_chart(
        history.set_index("date")["water_used"]
    )

    total_usage = sum(
        item["water_used"]
        for item in st.session_state.records
    )

    st.metric("Total Recorded Water Usage", f"{total_usage} L")

    csv_data = history.to_csv(index=False)

    st.download_button(
        "Download Water Report",
        data=csv_data,
        file_name="water_usage_report.csv",
        mime="text/csv"
    )

else:
    st.info("No water records available. Save your first record.")

st.divider()

st.header("🌱 Water Saving Tips")

st.write("1. Close taps when not in use.")
st.write("2. Repair leaking pipes.")
st.write("3. Avoid unnecessary water usage.")
st.write("4. Reuse water whenever possible.")
st.write("5. Monitor daily water consumption.")

st.success("Our Goal: Save Water, Save Life!")

st.caption(
    "Smart Water Monitoring System | Python Project"
)

st.write(
    "Last Updated:",
    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)
# Weekly Water Usage Report

st.subheader("Weekly Water Usage Report")

if "history" in st.session_state and len(st.session_state.history) > 0:
    weekly_data = pd.DataFrame(st.session_state.history)

    st.write("Your water usage records:")
    st.dataframe(weekly_data, use_container_width=True)

    if "Water Used" in weekly_data.columns:
        weekly_total = weekly_data["Water Used"].sum()
        st.metric("Total Weekly Water Usage", f"{weekly_total} Litres")
else:
    st.info("No weekly water usage records available yet.")

st.subheader("Water Conservation Goal")

goal = st.number_input(
    "Set your weekly water saving goal (Litres)",
    min_value=1,
    value=100
)

st.write(f"Your weekly saving target is {goal} Litres.")

st.subheader("Water Saving Progress")

if "history" in st.session_state and len(st.session_state.history) > 0:
    if weekly_total <= goal:
        st.success("Great! You are within your water saving goal.")
    else:
        st.warning("Try to reduce your water usage next week.")
        # Monthly Water Usage Analysis

st.subheader("Monthly Water Usage Analysis")

st.write("Analyze your water consumption and improve water-saving habits.")

monthly_goal = st.number_input(
    "Set Monthly Water Usage Limit (Litres)",
    min_value=1,
    value=3000,
    key="monthly_goal"
)

st.metric("Monthly Water Limit", f"{monthly_goal} Litres")

if "history" in st.session_state and len(st.session_state.history) > 0:
    monthly_data = pd.DataFrame(st.session_state.history)

    st.write("Monthly Usage Records")
    st.dataframe(monthly_data, use_container_width=True)

    st.success("Monthly water usage records are available.")

    st.write("Monthly Water Conservation Tips")

    tips = [
        "Turn off taps when not in use.",
        "Repair leaking taps.",
        "Reuse water for gardening.",
        "Avoid unnecessary water usage.",
        "Monitor water consumption regularly."
    ]

    for tip in tips:
        st.write("•", tip)
else:
    st.info("No monthly records available yet.")

st.subheader("Monthly Saving Reminder")
st.write("Check your water usage regularly to save water.")
# Daily Water Saving Recommendations

st.subheader("Daily Water Saving Recommendations")

water_saving_tips = {
    "Morning": [
        "Turn off taps while brushing.",
        "Use a bucket instead of a running shower.",
        "Check taps for leakage."
    ],
    "Afternoon": [
        "Reuse leftover water for plants.",
        "Avoid unnecessary washing.",
        "Use water carefully while cleaning."
    ],
    "Evening": [
        "Check the water storage tank.",
        "Close taps properly.",
        "Review your daily water usage."
    ]
}

selected_time = st.selectbox(
    "Select Time of Day",
    ["Morning", "Afternoon", "Evening"]
)

st.write("Recommended Water Saving Tips:")

for recommendation in water_saving_tips[selected_time]:
    st.info(recommendation)

st.subheader("Water Conservation Reminder")

reminder = st.checkbox("I will save water today.")

if reminder:
    st.success("Great! Every drop counts.")

st.subheader("Water Saving Awareness")

st.write(
    "Saving water protects the environment "
    "and helps future generations."
)

st.write("Monitor water usage every day.")

st.write("Reduce unnecessary water consumption.")

st.write("Report water leakage when noticed.")

st.write("Use water responsibly at home and college.")

st.write("Together, we can protect our water resources.")
st.write("Every drop of water is valuable.")
st.write("Save water today for a better tomorrow.")

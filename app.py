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
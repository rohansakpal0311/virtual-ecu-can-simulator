
import streamlit as st
import json
import os
import time

st.set_page_config(
    page_title="Automotive ECU Monitor",
    page_icon="🚗",
    layout="wide"
)

DATA_FILE = "vehicle_data.json"

def read_vehicle_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            pass

    return {
        "rpm": 0,
        "temperature": 0,
        "brake_status": 0,
        "brake_pressure": 0
    }


data = read_vehicle_data()

rpm = data["rpm"]
temperature = data["temperature"]
brake_status = data["brake_status"]
brake_pressure = data["brake_pressure"]

st.title("🚗 Automotive ECU Monitoring System")
st.caption("Virtual ECU & CAN Bus Communication Simulator")

st.divider()

# Engine monitoring
st.header("Engine Monitoring")

col1, col2 = st.columns(2)

with col1:
    st.metric("Engine Speed", f"{rpm} RPM")
    st.progress(min(rpm / 6000, 1.0))
    st.caption("Simulated range: 800–6000 RPM")

with col2:
    st.metric("Engine Temperature", f"{temperature} °C")
    st.progress(min(temperature / 120, 1.0))

    if temperature >= 100:
        st.warning("High engine temperature detected!")
    else:
        st.success("Engine temperature within simulation limits")

st.divider()

# Braking monitoring
st.header("Braking System")

col3, col4 = st.columns(2)

with col3:
    if brake_status:
        st.error("BRAKE: ON")
    else:
        st.success("BRAKE: OFF")

with col4:
    st.metric("Brake Pressure", f"{brake_pressure}%")
    st.progress(min(brake_pressure / 100, 1.0))

st.divider()

# System information
st.header("System Information")

col5, col6, col7 = st.columns(3)

col5.metric("Connected ECUs", "3")
col6.metric("CAN Engine ID", "0x100")
col7.metric("CAN Brake ID", "0x200")

st.caption("Communication: Virtual CAN Bus | Data source: Dashboard ECU")

time.sleep(1)
st.rerun()


import streamlit as st
import json
import os
import time

from can_monitor import check_communication

st.set_page_config(
    page_title="Automotive ECU Monitor",
    page_icon="🚗",
    layout="wide"
)

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "vehicle_data.json"
)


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
        "brake_pressure": 0,
        "engine_last_seen": None,
        "braking_last_seen": None
    }


data = read_vehicle_data()

rpm = data["rpm"]
temperature = data["temperature"]
brake_status = data["brake_status"]
brake_pressure = data["brake_pressure"]

engine_status, braking_status = check_communication()

st.title("🚗 Automotive ECU Monitoring System")
st.caption("Virtual ECU & CAN Bus Communication Simulator")

st.divider()

st.header("Engine Monitoring")

col1, col2 = st.columns(2)

with col1:
    st.metric("Engine Speed", f"{rpm} RPM")
    st.progress(min(rpm / 6000, 1.0))

with col2:
    st.metric("Engine Temperature", f"{temperature} °C")
    st.progress(min(temperature / 120, 1.0))

    if temperature >= 100:
        st.warning("High simulated engine temperature!")
    else:
        st.success("Temperature within simulation limits")

st.divider()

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

st.header("CAN Communication Monitoring")

col5, col6 = st.columns(2)

with col5:
    st.subheader("Engine ECU")

    if engine_status == "NORMAL":
        st.success("Communication: NORMAL")
    elif engine_status == "FAULT":
        st.error("Communication: FAULT")
    else:
        st.warning("Communication: WAITING")

with col6:
    st.subheader("Braking ECU")

    if braking_status == "NORMAL":
        st.success("Communication: NORMAL")
    elif braking_status == "FAULT":
        st.error("Communication: FAULT")
    else:
        st.warning("Communication: WAITING")

st.divider()

st.header("System Information")

col7, col8, col9 = st.columns(3)

col7.metric("Connected ECUs", "3")
col8.metric("Engine CAN ID", "0x100")
col9.metric("Braking CAN ID", "0x200")

st.caption("Communication: Virtual CAN Bus")

time.sleep(1)
st.rerun()

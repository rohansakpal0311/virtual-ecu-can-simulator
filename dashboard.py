
import streamlit as st
import json
import os
import csv
import time

from can_monitor import check_communication

st.set_page_config(
    page_title="Automotive ECU Monitor",
    page_icon="🚗",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "vehicle_data.json")
STATS_FILE = os.path.join(BASE_DIR, "can_stats.json")
FAULT_LOG_FILE = os.path.join(BASE_DIR, "fault_history.csv")


# Read JSON files
def read_json_file(file_path, default):

    try:
        with open(file_path, "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return default


# Read fault history CSV
def read_fault_history():

    try:
        with open(FAULT_LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except (FileNotFoundError, OSError):
        return []


# Calculate fault statistics
def calculate_fault_statistics(fault_history):

    total_detected = 0
    total_cleared = 0

    engine_faults = 0
    braking_faults = 0

    active_faults = {}

    for record in fault_history:

        ecu = record["ECU Name"]
        fault_type = record["Fault Type"]
        event = record["Event"]

        fault_key = (ecu, fault_type)

        if event in ["INJECTED", "STOPPED"]:

            total_detected += 1

            if ecu == "Engine ECU":
                engine_faults += 1

            elif ecu == "Braking ECU":
                braking_faults += 1

            active_faults[fault_key] = True

        elif event in ["CLEARED", "RECOVERED"]:

            total_cleared += 1
            active_faults.pop(fault_key, None)

    return {
        "total_detected": total_detected,
        "total_cleared": total_cleared,
        "active_faults": len(active_faults),
        "engine_faults": engine_faults,
        "braking_faults": braking_faults
    }


# Read vehicle data
def read_vehicle_data():

    return read_json_file(
        DATA_FILE,
        {
            "rpm": 0,
            "temperature": 0,
            "brake_status": 0,
            "brake_pressure": 0,
            "engine_last_seen": None,
            "braking_last_seen": None
        }
    )


# Read CAN statistics
def read_can_stats():

    return read_json_file(
        STATS_FILE,
        {
            "Engine ECU": {
                "message_count": 0,
                "frequency_hz": 0.0
            },
            "Braking ECU": {
                "message_count": 0,
                "frequency_hz": 0.0
            }
        }
    )


# Load all data
data = read_vehicle_data()
stats = read_can_stats()
fault_history = read_fault_history()

fault_stats = calculate_fault_statistics(fault_history)

rpm = data["rpm"]
temperature = data["temperature"]
brake_status = data["brake_status"]
brake_pressure = data["brake_pressure"]

engine_status, braking_status = check_communication()

high_rpm = rpm > 6500
high_temperature = temperature > 120
high_brake_pressure = brake_pressure > 100

engine_stats = stats["Engine ECU"]
braking_stats = stats["Braking ECU"]

engine_count = engine_stats["message_count"]
braking_count = braking_stats["message_count"]

total_messages = engine_count + braking_count


# Dashboard Title
st.title("🚗 Automotive ECU Monitoring System")
st.caption("Virtual ECU & CAN Bus Communication Simulator")

st.divider()


# Engine Monitoring
st.header("Engine Monitoring")

col1, col2 = st.columns(2)

with col1:

    st.metric("Engine Speed", f"{rpm} RPM")
    st.progress(min(max(rpm / 7000, 0.0), 1.0))

    if high_rpm:
        st.error("HIGH RPM FAULT DETECTED!")
    else:
        st.success("Engine RPM: NORMAL")


with col2:

    st.metric("Engine Temperature", f"{temperature} °C")
    st.progress(min(max(temperature / 130, 0.0), 1.0))

    if high_temperature:
        st.error("HIGH TEMPERATURE FAULT DETECTED!")
    else:
        st.success("Temperature: NORMAL")


st.divider()


# Engine Sensor Fault Monitoring
st.header("Engine Sensor Fault Monitoring")

if high_rpm or high_temperature:

    st.error("ENGINE SENSOR FAULT DETECTED")

    if high_rpm:
        st.warning(f"Abnormal RPM detected: {rpm}")

    if high_temperature:
        st.warning(f"Abnormal temperature detected: {temperature} °C")

else:
    st.success("ALL ENGINE SENSORS NORMAL")


st.divider()


# Braking System
st.header("Braking System")

col3, col4 = st.columns(2)

with col3:

    if brake_status:
        st.error("BRAKE: ON")
    else:
        st.success("BRAKE: OFF")


with col4:

    st.metric("Brake Pressure", f"{brake_pressure}%")
    st.progress(min(max(brake_pressure / 120, 0.0), 1.0))

    if high_brake_pressure:
        st.error("HIGH BRAKE PRESSURE FAULT DETECTED!")
    else:
        st.success("Brake Pressure: NORMAL")


st.divider()


# Braking Fault Monitoring
st.header("Braking System Fault Monitoring")

if high_brake_pressure:

    st.error("BRAKING SYSTEM SENSOR FAULT DETECTED")
    st.warning(f"Abnormal brake pressure: {brake_pressure}%")

else:
    st.success("BRAKING SYSTEM SENSORS NORMAL")


st.divider()


# CAN Communication Monitoring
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


# CAN Bus Message Monitoring - Five Columns
st.header("CAN Bus Message Monitoring")

col7, col8, col9, col10, col11 = st.columns(5)

col7.metric("Total CAN Messages", total_messages)

col8.metric("Engine ECU Messages", engine_count)

col9.metric("Braking ECU Messages", braking_count)

col10.metric(
    "Engine ECU Frequency",
    f"{engine_stats['frequency_hz']} Hz"
)

col11.metric(
    "Braking ECU Frequency",
    f"{braking_stats['frequency_hz']} Hz"
)


st.divider()


# Automatic Fault Statistics - Five Columns
st.header("Automatic Fault Statistics")

col15, col16, col17, col18, col19 = st.columns(5)

col15.metric(
    "Total Fault Events",
    fault_stats["total_detected"]
)

col16.metric(
    "Cleared Events",
    fault_stats["total_cleared"]
)

col17.metric(
    "Active Faults",
    fault_stats["active_faults"]
)

col18.metric(
    "Engine ECU Fault Events",
    fault_stats["engine_faults"]
)

col19.metric(
    "Braking ECU Fault Events",
    fault_stats["braking_faults"]
)

if fault_stats["active_faults"] > 0:
    st.error("ACTIVE FAULTS REQUIRE ATTENTION")
else:
    st.success("NO ACTIVE FAULTS RECORDED")


st.divider()


# ECU Fault Event History
st.header("ECU Fault Event History")

if fault_history:

    st.dataframe(
        fault_history[::-1],
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No fault events recorded yet.")


st.divider()


# System Information
st.header("System Information")

col12, col13, col14 = st.columns(3)

col12.metric("Connected ECUs", "3")

col13.metric("Engine CAN ID", "0x100")

col14.metric("Braking CAN ID", "0x200")

st.caption("Communication: Virtual CAN Bus")


# Automatic Dashboard Refresh
time.sleep(1)
st.rerun()

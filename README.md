# Virtual ECU and CAN Bus Communication Simulator

A Python-based automotive simulation project that demonstrates communication between multiple Electronic Control Units (ECUs) over a virtual CAN bus.

The project simulates Engine ECU, Braking ECU, and Dashboard ECU communication, including real-time vehicle data monitoring, fault injection, ECU communication failure detection, and fault event logging.

## Project Overview

Modern vehicles use multiple Electronic Control Units (ECUs) to control and monitor different vehicle functions.

This project demonstrates how different ECUs exchange information through a Controller Area Network (CAN) bus.

### Main Features

- Multiple ECU simulation using Python.
- Virtual CAN bus communication using `python-can`.
- Engine RPM and temperature monitoring.
- Braking status and pressure monitoring.
- Real-time Streamlit dashboard.
- Automatic ECU communication monitoring.
- ECU communication failure simulation and recovery.
- Fault injection and fault detection.
- CAN message logging in CSV format.
- ECU message frequency statistics.
- Fault event history and statistics.

## System Architecture

```mermaid
flowchart TD
    A[Engine ECU - Python] --> D[Virtual CAN Bus]
    B[Braking ECU - Python] --> D
    D --> E[Dashboard ECU]
    E --> F[Vehicle Data - JSON]
    E --> G[CAN Message Logger - CSV]
    F --> H[Streamlit Dashboard]
    F --> I[Communication Fault Monitor]
    I --> H
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | ECU simulation and application logic |
| python-can | Virtual CAN bus communication |
| Streamlit | Real-time monitoring dashboard |
| Pandas | Data handling |
| JSON | Vehicle data storage |
| CSV | CAN message and fault event logging |
| Threading | Concurrent ECU execution |

## ECU Configuration

| ECU | CAN ID | Function |
|---|---|---|
| Engine ECU | 0x100 | Sends engine RPM and temperature |
| Braking ECU | 0x200 | Sends brake status and pressure |
| Dashboard ECU | Receiver | Receives and processes CAN messages |

### Engine ECU

Generates simulated:
- Engine RPM
- Engine temperature

### Braking ECU

Generates simulated:
- Brake ON/OFF status
- Brake pressure

### Dashboard ECU

Receives CAN messages and:
- Decodes vehicle information.
- Updates vehicle data.
- Detects abnormal sensor values.
- Logs received CAN messages.

## Fault Injection and Monitoring

The simulator supports manual fault injection and ECU communication failure testing.

| Command | Description |
|---|---|
| 1 | Stop Engine ECU |
| 2 | Restart Engine ECU |
| 3 | Stop Braking ECU |
| 4 | Restart Braking ECU |
| 5 | Inject High RPM Fault |
| 6 | Inject High Temperature Fault |
| 7 | Clear Engine Fault |
| 8 | Inject High Brake Pressure Fault |
| 9 | Clear Braking Fault |
| q | Quit Simulator |

### Communication Monitoring

The system monitors ECU communication using message timestamps.

- NORMAL: ECU messages are being received.
- FAULT: No new message received within the configured timeout.
- WAITING: No valid ECU message timestamp is available.

### Fault Detection

The simulator detects:
- High engine RPM.
- High engine temperature.
- High brake pressure.
- ECU communication failures.

Fault injection is used for testing the monitoring system. These are simulated conditions, not real vehicle faults.

## Project Structure

```text
Virtual-ECU-CAN-Simulator/
│
├── ecu/
│   ├── engine_ecu.py
│   ├── braking_ecu.py
│   └── dashboard_ecu.py
│
├── docs/
│
├── main.py
├── vehicle_data.py
├── vehicle_data.json
├── can_monitor.py
├── can_logger.py
├── can_messages.csv
├── can_stats.json
├── fault_history.csv
├── dashboard.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rohansakpal0311/virtual-ecu-can-simulator.git
cd virtual-ecu-can-simulator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Project

### 1. Start the ECU simulator

```bash
python main.py
```

### 2. Start the dashboard

Open a second PowerShell terminal, activate the virtual environment, and run:

```bash
streamlit run dashboard.py
```

The Streamlit dashboard will open in your browser.

## Dashboard Monitoring

The dashboard displays:

- Engine RPM and temperature.
- Braking status and pressure.
- ECU communication status.
- CAN bus message statistics.
- ECU message frequency.
- Automatic fault statistics.
- ECU fault event history.

## Learning Objectives

This project demonstrates practical understanding of:

- Automotive ECU architecture.
- CAN bus communication concepts.
- CAN message encoding and decoding.
- Multi-threaded programming.
- Fault detection and monitoring.
- Vehicle data acquisition.
- Real-time monitoring systems.

## Future Improvements

- Implement CAN message validation and error handling.
- Add CAN signal encoding using DBC files.
- Introduce diagnostic communication concepts.
- Add automated unit and integration tests.
- Explore AUTOSAR architecture concepts.
- Explore hardware-based CAN communication.

## Disclaimer

This is an educational software simulation using a virtual CAN bus. It is not connected to a real vehicle and is not intended for safety-critical automotive applications.

## Author

**Rohan Sakpal**

MSc Automotive Software Engineering  
Technische Universität Chemnitz, Germany

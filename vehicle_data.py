
import json
import threading
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "vehicle_data.json"

data_lock = threading.Lock()

vehicle_data = {
    "rpm": 0,
    "temperature": 0,
    "brake_status": 0,
    "brake_pressure": 0,
    "engine_last_seen": None,
    "braking_last_seen": None
}


def update_vehicle_data(updates):

    with data_lock:
        vehicle_data.update(updates)

        with open(DATA_FILE, "w") as file:
            json.dump(vehicle_data, file, indent=4)

        print("JSON UPDATED:", vehicle_data)

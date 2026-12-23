
import time
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "vehicle_data.json"

TIMEOUT_SECONDS = 3


def check_communication():

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return "WAITING", "WAITING"

    current_time = time.time()

    engine_last_seen = data.get("engine_last_seen")
    braking_last_seen = data.get("braking_last_seen")

    if engine_last_seen is None:
        engine_status = "WAITING"
    elif current_time - engine_last_seen > TIMEOUT_SECONDS:
        engine_status = "FAULT"
    else:
        engine_status = "NORMAL"

    if braking_last_seen is None:
        braking_status = "WAITING"
    elif current_time - braking_last_seen > TIMEOUT_SECONDS:
        braking_status = "FAULT"
    else:
        braking_status = "NORMAL"

    return engine_status, braking_status

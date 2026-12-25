
import csv
import json
import threading
from pathlib import Path
from datetime import datetime
import time

BASE_DIR = Path(__file__).resolve().parent

LOG_FILE = BASE_DIR / "can_messages.csv"
STATS_FILE = BASE_DIR / "can_stats.json"
FAULT_LOG_FILE = BASE_DIR / "fault_history.csv"

logger_lock = threading.Lock()

stats = {
    "Engine ECU": {
        "message_count": 0,
        "frequency_hz": 0.0,
        "last_message_time": None
    },
    "Braking ECU": {
        "message_count": 0,
        "frequency_hz": 0.0,
        "last_message_time": None
    }
}


def log_can_message(can_id, ecu_name, data):

    current_time = time.time()

    with logger_lock:

        file_exists = LOG_FILE.is_file()

        with open(LOG_FILE, "a", newline="") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Timestamp",
                    "CAN ID",
                    "ECU Name",
                    "Data"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                hex(can_id),
                ecu_name,
                str(data)
            ])

        if ecu_name in stats:

            ecu_stats = stats[ecu_name]

            previous_time = ecu_stats["last_message_time"]

            ecu_stats["message_count"] += 1

            if previous_time is not None:
                interval = current_time - previous_time

                if interval > 0:
                    ecu_stats["frequency_hz"] = round(
                        1 / interval, 2
                    )

            ecu_stats["last_message_time"] = current_time

        with open(STATS_FILE, "w") as file:
            json.dump(stats, file, indent=4)


def log_fault_event(ecu_name, fault_type, event):

    with logger_lock:

        file_exists = FAULT_LOG_FILE.is_file()

        with open(FAULT_LOG_FILE, "a", newline="") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Timestamp",
                    "ECU Name",
                    "Fault Type",
                    "Event"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ecu_name,
                fault_type,
                event
            ])

        print(
            f"FAULT EVENT LOGGED | {ecu_name} | "
            f"{fault_type} | {event}"
        )

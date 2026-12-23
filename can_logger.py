
import csv
import os
from datetime import datetime

LOG_FILE = "can_messages.csv"


def log_can_message(can_id, ecu_name, data):

    file_exists = os.path.isfile(LOG_FILE)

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

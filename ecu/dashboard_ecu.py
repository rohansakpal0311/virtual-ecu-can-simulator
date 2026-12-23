
import can
import time

from vehicle_data import update_vehicle_data
from can_logger import log_can_message


class DashboardECU:

    def __init__(self, bus):
        self.bus = bus

    def receive_data(self):

        print("\nDashboard ECU Started")
        print("---------------------")

        while True:

            message = self.bus.recv()

            if message is None:
                continue

            can_id = message.arbitration_id
            data = list(message.data)

            current_time = time.time()

            if can_id == 0x100:

                rpm = data[0] | (data[1] << 8)
                temperature = data[2]

                update_vehicle_data({
                    "rpm": rpm,
                    "temperature": temperature,
                    "engine_last_seen": current_time
                })

                log_can_message(
                    can_id,
                    "Engine ECU",
                    data
                )

                print(
                    f"Dashboard | RPM: {rpm} | "
                    f"Temperature: {temperature}°C"
                )

            elif can_id == 0x200:

                brake_status = data[0]
                brake_pressure = data[1]

                update_vehicle_data({
                    "brake_status": brake_status,
                    "brake_pressure": brake_pressure,
                    "braking_last_seen": current_time
                })

                log_can_message(
                    can_id,
                    "Braking ECU",
                    data
                )

                print(
                    f"Dashboard | Brake: "
                    f"{'ON' if brake_status else 'OFF'} | "
                    f"Pressure: {brake_pressure}%"
                )

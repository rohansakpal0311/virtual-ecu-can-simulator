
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

            # Engine ECU Messages
            if can_id == 0x100:

                rpm = data[0] | (data[1] << 8)
                temperature = data[2]

                # Detect abnormal engine sensor values
                if rpm > 6500:
                    print("WARNING: HIGH ENGINE RPM DETECTED!")

                if temperature > 120:
                    print("WARNING: HIGH ENGINE TEMPERATURE DETECTED!")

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

            # Braking ECU Messages
            elif can_id == 0x200:

                brake_status = data[0]
                brake_pressure = data[1]

                # Detect abnormal brake pressure
                if brake_pressure > 100:
                    print("WARNING: HIGH BRAKE PRESSURE DETECTED!")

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

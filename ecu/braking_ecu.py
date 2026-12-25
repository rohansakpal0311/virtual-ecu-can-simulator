
import can
import time
import random


class BrakingECU:

    def __init__(self, bus):
        self.bus = bus
        self.running = True
        self.fault_mode = None

    def generate_brake_data(self):

        brake_status = random.choice([0, 1])

        if brake_status == 1:
            brake_pressure = random.randint(20, 100)
        else:
            brake_pressure = 0

        # Inject abnormal brake pressure
        if self.fault_mode == "HIGH_BRAKE_PRESSURE":
            brake_status = 1
            brake_pressure = 120

        data = [
            brake_status,
            brake_pressure
        ]

        message = can.Message(
            arbitration_id=0x200,
            data=data,
            is_extended_id=False
        )

        self.bus.send(message)

        print(
            f"Braking ECU | Brake: "
            f"{'ON' if brake_status else 'OFF'} | "
            f"Pressure: {brake_pressure}%"
        )

    def inject_fault(self, fault_type):

        self.fault_mode = fault_type
        print(f"BRAKING ECU FAULT INJECTED: {fault_type}")

    def clear_fault(self):

        self.fault_mode = None
        print("BRAKING ECU FAULT CLEARED")

    def stop(self):

        self.running = False
        print("BRAKING ECU FAILURE SIMULATED")

    def restart(self):

        self.running = True
        print("BRAKING ECU RESTARTED")

    def run(self):

        while True:

            if self.running:
                self.generate_brake_data()

            time.sleep(2)

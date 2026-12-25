
import can
import time
import random


class EngineECU:

    def __init__(self, bus):
        self.bus = bus
        self.running = True
        self.fault_mode = None

    def generate_engine_data(self):

        # Generate normal engine sensor values
        rpm = random.randint(800, 6000)
        temperature = random.randint(70, 110)

        # Inject abnormal sensor values
        if self.fault_mode == "HIGH_RPM":
            rpm = 7000

        elif self.fault_mode == "HIGH_TEMPERATURE":
            temperature = 130

        data = [
            rpm & 0xFF,
            (rpm >> 8) & 0xFF,
            temperature
        ]

        message = can.Message(
            arbitration_id=0x100,
            data=data,
            is_extended_id=False
        )

        self.bus.send(message)

        print(
            f"Engine ECU | RPM: {rpm} | "
            f"Temperature: {temperature}°C"
        )

    def inject_fault(self, fault_type):

        self.fault_mode = fault_type

        print(f"ENGINE ECU FAULT INJECTED: {fault_type}")

    def clear_fault(self):

        self.fault_mode = None

        print("ENGINE ECU FAULT CLEARED")

    def stop(self):

        self.running = False
        print("ENGINE ECU FAILURE SIMULATED")

    def restart(self):

        self.running = True
        print("ENGINE ECU RESTARTED")

    def run(self):

        while True:

            if self.running:
                self.generate_engine_data()

            time.sleep(1)

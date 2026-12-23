
import can
import time
import random


class EngineECU:

    def __init__(self, bus):
        self.bus = bus

    def generate_engine_data(self):

        rpm = random.randint(800, 6000)
        temperature = random.randint(70, 110)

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

        print(f"Engine ECU | RPM: {rpm} | Temperature: {temperature}°C")

    def run(self):

        while True:
            self.generate_engine_data()
            time.sleep(1)

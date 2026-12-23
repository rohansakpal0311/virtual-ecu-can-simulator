
import can
import time
import random


class BrakingECU:

    def __init__(self, bus):
        self.bus = bus

    def generate_brake_data(self):

        brake_status = random.choice([0, 1])

        if brake_status == 1:
            brake_pressure = random.randint(20, 100)
        else:
            brake_pressure = 0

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

    def run(self):

        while True:
            self.generate_brake_data()
            time.sleep(2)

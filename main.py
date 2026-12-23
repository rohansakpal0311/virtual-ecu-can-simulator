
import can
import threading
import time

from ecu.engine_ecu import EngineECU
from ecu.dashboard_ecu import DashboardECU
from ecu.braking_ecu import BrakingECU

from vehicle_data import update_vehicle_data


def main():

    engine_bus = can.Bus(
        interface="virtual",
        channel="vehicle_bus"
    )

    braking_bus = can.Bus(
        interface="virtual",
        channel="vehicle_bus"
    )

    dashboard_bus = can.Bus(
        interface="virtual",
        channel="vehicle_bus"
    )

    engine = EngineECU(engine_bus)
    braking = BrakingECU(braking_bus)
    dashboard = DashboardECU(dashboard_bus)

    # Initialise communication monitoring timers
    start_time = time.time()

    update_vehicle_data({
        "engine_last_seen": start_time,
        "braking_last_seen": start_time
    })

    print("Virtual Automotive CAN Simulator Started")
    print("-----------------------------------------")
    print("Engine ECU: Running")
    print("Braking ECU: Running")
    print("Dashboard ECU: Running")
    print("CAN Communication Monitoring: Enabled")

    # Dashboard ECU thread
    dashboard_thread = threading.Thread(
        target=dashboard.receive_data,
        daemon=True
    )

    # Engine ECU thread
    engine_thread = threading.Thread(
        target=engine.run,
        daemon=True
    )

    # Braking ECU thread
    braking_thread = threading.Thread(
        target=braking.run,
        daemon=True
    )

    # Start all three ECUs
    dashboard_thread.start()
    engine_thread.start()
    braking_thread.start()

    try:
        while True:
            threading.Event().wait(1)

    except KeyboardInterrupt:
        print("\nSimulator stopped.")

    finally:
        engine_bus.shutdown()
        braking_bus.shutdown()
        dashboard_bus.shutdown()


if __name__ == "__main__":
    main()

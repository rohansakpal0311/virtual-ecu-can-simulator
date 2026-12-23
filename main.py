
import can
import threading

from ecu.engine_ecu import EngineECU
from ecu.dashboard_ecu import DashboardECU
from ecu.braking_ecu import BrakingECU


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

    print("Virtual Automotive CAN Simulator Started")
    print("-----------------------------------------")

    dashboard_thread = threading.Thread(
        target=dashboard.receive_data,
        daemon=True
    )

    engine_thread = threading.Thread(
        target=engine.run,
        daemon=True
    )

    braking_thread = threading.Thread(
        target=braking.run,
        daemon=True
    )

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

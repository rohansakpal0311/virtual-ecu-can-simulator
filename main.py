
import can
import threading
import time

from ecu.engine_ecu import EngineECU
from ecu.dashboard_ecu import DashboardECU
from ecu.braking_ecu import BrakingECU

from vehicle_data import update_vehicle_data
from can_logger import log_fault_event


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

    start_time = time.time()

    update_vehicle_data({
        "engine_last_seen": start_time,
        "braking_last_seen": start_time
    })

    print("\nVirtual Automotive CAN Simulator Started")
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

    print("\nECU CONTROL COMMANDS")
    print("--------------------")
    print("1 - Stop Engine ECU")
    print("2 - Restart Engine ECU")
    print("3 - Stop Braking ECU")
    print("4 - Restart Braking ECU")
    print("5 - Inject High RPM Fault")
    print("6 - Inject High Temperature Fault")
    print("7 - Clear Engine Fault")
    print("8 - Inject High Brake Pressure Fault")
    print("9 - Clear Braking Fault")
    print("q - Quit Simulator")

    try:

        while True:

            command = input("\nEnter command: ").strip().lower()

            if command == "1":

                if engine.running:
                    engine.stop()
                    log_fault_event(
                        "Engine ECU",
                        "COMMUNICATION",
                        "STOPPED"
                    )
                else:
                    print("Engine ECU is already stopped.")

            elif command == "2":

                if not engine.running:
                    engine.restart()
                    log_fault_event(
                        "Engine ECU",
                        "COMMUNICATION",
                        "RECOVERED"
                    )
                else:
                    print("Engine ECU is already running.")

            elif command == "3":

                if braking.running:
                    braking.stop()
                    log_fault_event(
                        "Braking ECU",
                        "COMMUNICATION",
                        "STOPPED"
                    )
                else:
                    print("Braking ECU is already stopped.")

            elif command == "4":

                if not braking.running:
                    braking.restart()
                    log_fault_event(
                        "Braking ECU",
                        "COMMUNICATION",
                        "RECOVERED"
                    )
                else:
                    print("Braking ECU is already running.")

            elif command == "5":
                engine.inject_fault("HIGH_RPM")
                log_fault_event(
                    "Engine ECU",
                    "HIGH_RPM",
                    "INJECTED"
                )

            elif command == "6":
                engine.inject_fault("HIGH_TEMPERATURE")
                log_fault_event(
                    "Engine ECU",
                    "HIGH_TEMPERATURE",
                    "INJECTED"
                )

            elif command == "7":

                active_fault = engine.fault_mode

                if active_fault is not None:
                    log_fault_event(
                        "Engine ECU",
                        active_fault,
                        "CLEARED"
                    )

                engine.clear_fault()

            elif command == "8":
                braking.inject_fault("HIGH_BRAKE_PRESSURE")
                log_fault_event(
                    "Braking ECU",
                    "HIGH_BRAKE_PRESSURE",
                    "INJECTED"
                )

            elif command == "9":

                active_fault = braking.fault_mode

                if active_fault is not None:
                    log_fault_event(
                        "Braking ECU",
                        active_fault,
                        "CLEARED"
                    )

                braking.clear_fault()

            elif command == "q":
                print("Stopping simulator...")
                break

            else:
                print("Invalid command.")

    except KeyboardInterrupt:
        print("\nSimulator interrupted.")

    finally:
        engine_bus.shutdown()
        braking_bus.shutdown()
        dashboard_bus.shutdown()

        print("Virtual CAN Simulator Stopped.")


if __name__ == "__main__":
    main()

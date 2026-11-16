import time
import csv
from fleet_engine import LivestockLogisticsEngine


def run_supply_chain_audit(log_filename):
    """Parses historical CSV logs to extract key supply chain exceptions."""
    print("\n--- RUNNING COLD-CHAIN BUSINESS INTELLIGENCE REPORT --- ")
    total_scans = 0
    critical_incidents = 0
    temperatures = []

    try:
        with open(log_filename, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                total_scans += 1
                temperatures.append(float(row["Temperature_C"]))
                if row["Status"] == "CRITICAL_HAZARD":
                    critical_incidents += 1
                    print(F"🚨 Hazard Flagged: {row['Timestamp']} | {row['Truck_ID']} ({row['Cargo_Type']}) reached "
                          F"{row['Temperature_C']}℃ on route '{row['Route']}'")

        if total_scans > 0:
            avg_temp = round(sum(temperatures) / len(temperatures), 2)
            print("\n=============== SUMMARY STATS ===============")
            print(f"Total Telemetry Data Packets Cleaned: {total_scans}")
            print(f"Average Fleet Temperature Recorded: {avg_temp}℃")
            print(f"Total Spoilage Risks Intercepted: {critical_incidents}")
            print(f"Fleet Integrity Rating: {round(((total_scans - critical_incidents) / total_scans) * 100, 2)}%")
            print("===============================================")
    except FileNotFoundError:
        print("Audit Failure: No track logs found to analyze.")


if __name__ == "__main__":
    db_file = "cold_chain_telemetry.csv"

    # initialize the software module
    tracker = LivestockLogisticsEngine(log_filename=db_file)

    print("Initiating live Fleet Connection... Streaming 5 cycles of IoT data packets. \n")

    # Run active live-streaming loops
    for cycle in range(1, 6):
        print(f"Processing Data Batch Transmission #{cycle}...")
        live_data = tracker.process_telemetry_tick()

        # Print real-time feed directly to system stream
        for row in live_data:
            print(f"  -> Streamed: {row[1]} | {row[3]} | Temp: {row[4]}℃ | Status: {row[5]}")

            time.sleep(1.5)  # Pause tracker to simulate real-world data tracking interval

    # Trigger automated data reporting once simulation ends
    run_supply_chain_audit(db_file)

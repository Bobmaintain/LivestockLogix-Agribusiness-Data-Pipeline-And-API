import csv
import random
import os
from datetime import datetime


class LivestockLogisticsEngine:
    """Core engine to monitor livestock product cold-chains and export data analytics."""

    def __init__(self, log_filename="cold_chains_telemetry.csv"):
        self.log_filename = log_filename
        self.trucks = {
            "TRK-701": {"route": "Al-Wafra Dairy Hub", "temp": 2.8, "cargo": "Raw Milk", "capacity_liters": 15000},
            "TRK-702": {"route": "Al-Abdali Poultry Line", "temp": -1.5, "cargo": "Processed Poultry", "capacity_liters": 8000},
            "TRK-703": {"route": "Jahra Meat Distribution", "temp": 1.1, "cargo": "Chilled Beef", "capacity_liters": 12000}
        }
        self._initialize_csv()

    def _initialize_csv(self):
        """Creates the database tracking ledger if it doesn't already exist."""
        if not os.path.exists(self.log_filename):
            with open(self.log_filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Timestamp", "Truck_ID", "Route", "Cargo_Type", "Temperature_C", "Status"])

    def process_telemetry_tick(self):
        """Simulates real-time IoT sensor transmissions and evaluates cargo thresholds."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        processed_records = []

        for t_id, data in self.trucks.items():
            # Simulate real-world operational fluctuations
            temp_fluctuation = round(random.uniform(-0.4, 0.7), 2)
            data["temp"] = round(data["temp"] + temp_fluctuation, 2)

            # Determine standard safety thresholds per animal asset type
            is_critical = False
            if data["cargo"] == "Raw Milk" and data["temp"] > 4.0:
                is_critical = True
            elif data["cargo"] == "Processed Poultry" and data["temp"] > 0.0:
                is_critical = True
            elif data["cargo"] == "Chilled Beef" and data["temp"] > 3.0:
                is_critical = True

            status = "CRITICAL_HAZARD" if is_critical else "NOMINAL"

            record = [timestamp, t_id, data["route"], data["cargo"], data["temp"], status]
            processed_records.append(record)

        self._write_to_ledger(processed_records)
        return processed_records

    def _write_to_ledger(self, records):
        """Saves telemetry blocks securely into a flat-file database format."""
        try:
            with open(self.log_filename, mode="a", newline='') as file:
                writer = csv.writer(file)
                writer.writerows(records)
        except IOError as e:
            print(f"Database Write Error: Unable to log active telemetry. Details: {e}")



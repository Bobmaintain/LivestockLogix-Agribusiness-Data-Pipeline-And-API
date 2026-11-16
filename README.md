# LivestockLogix: Agribusiness Data Pipeline & API

This repository is a complete agribusiness data pipeline and API. It implements File I/O (CSV generation), Error Handling, Object-Oriented Programming (OOP), and Data Analytics parsing.

The codebase is separated into two distinct files:

## File 1: The Core Logic & Data Generator - fleet_engine.py
This file handles the logic for the trucks, processes the sensor data, and automatically logs the telemetry data into a structured CSV file for auditing



## File 2: The Execution & Report file - analytics_dashboard.py
This script runs the engine, simulates live streaming data packets over a short loop, and then reads back the CSV data to run automated business metrics - counting exactly how many times anomalies occurred.

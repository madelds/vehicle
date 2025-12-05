# Vehicle Management API Service

A CRUD API for managing vehicle records.

Installation:
    pip3 install flask

Usage:
    python3 vehicle_api.py

Testing:
    pytest vehicle_api.py

API Endpoints:
    GET    /vehicle          - List all vehicles
    POST   /vehicle          - Create a new vehicle
    GET    /vehicle/{vin}    - Get a specific vehicle
    PUT    /vehicle/{vin}    - Update a specific vehicle
    DELETE /vehicle/{vin}    - Delete a specific vehicle

Requirements:
    - Python 3.7+
    - Flask
    - pytest (for testing)
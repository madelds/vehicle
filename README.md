# Vehicle Management API Service

A CRUD API for managing vehicle records.

---

## Installation

```bash
pip3 install flask
```

---

## Usage

```bash
python3 vehicle_api.py
```

---

## Testing

```bash
pytest vehicle_api.py
```

---

## API Endpoints

| Method | Endpoint       | Description               |
| ------ | -------------- | ------------------------- |
| GET    | /vehicle       | List all vehicles         |
| POST   | /vehicle       | Create a new vehicle      |
| GET    | /vehicle/{vin} | Get a specific vehicle    |
| PUT    | /vehicle/{vin} | Update a specific vehicle |
| DELETE | /vehicle/{vin} | Delete a specific vehicle |

---

## Requirements

* Python 3.7+
* Flask
* pytest (for testing)

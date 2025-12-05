#!/usr/bin/env python3
"""
Vehicle API - handles CRUD operations for vehicles

Run: python3 vehicle_api.py
Test: pytest vehicle_api.py
"""

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///vehicles.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class Vehicle(db.Model):
    vin = db.Column(db.String(17), primary_key=True)
    manufacturer_name = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    horse_power = db.Column(db.Integer, nullable=False)
    model_name = db.Column(db.String, nullable=False)
    model_year = db.Column(db.Integer, nullable=False)
    purchase_price = db.Column(db.Float, nullable=False)
    fuel_type = db.Column(db.String, nullable=False)
    
    def to_dict(self):
        return {
            'vin': self.vin,
            'manufacturer_name': self.manufacturer_name,
            'description': self.description,
            'horse_power': self.horse_power,
            'model_name': self.model_name,
            'model_year': self.model_year,
            'purchase_price': self.purchase_price,
            'fuel_type': self.fuel_type
        }

# Check if all required fields exist and are valid
def validate(data, required=True):
    errors = {}
    fields = ['vin', 'manufacturer_name', 'description', 'horse_power', 
              'model_name', 'model_year', 'purchase_price', 'fuel_type']
    
    # Check required fields
    if required:
        for f in fields:
            if f not in data:
                errors[f] = f'{f} is required'
    
    # Check types
    if 'vin' in data and (not data['vin'] or len(str(data['vin'])) != 17):
        errors['vin'] = 'VIN must be 17 characters'
    if 'horse_power' in data and not isinstance(data['horse_power'], int):
        errors['horse_power'] = 'must be an integer'
    if 'model_year' in data and not isinstance(data['model_year'], int):
        errors['model_year'] = 'must be an integer'
    
    return errors

# GET /vehicle - get all vehicles
@app.route('/vehicle', methods=['GET'])
def get_all():
    vehicles = Vehicle.query.all()
    return jsonify([v.to_dict() for v in vehicles]), 200

# POST /vehicle - create new vehicle
@app.route('/vehicle', methods=['POST'])
def create():
    if not request.is_json:
        return jsonify({'error': 'Bad Request'}), 400
    
    try:
        data = request.get_json()
    except:
        return jsonify({'error': 'Bad Request'}), 400
    
    errors = validate(data, required=True)
    if errors:
        return jsonify({'error': 'Unprocessable Entity', 'validation_errors': errors}), 422
    
    # Check if VIN exists
    if Vehicle.query.filter(Vehicle.vin.ilike(data['vin'])).first():
        return jsonify({'error': 'Unprocessable Entity', 
                       'validation_errors': {'vin': 'already exists'}}), 422
    
    vehicle = Vehicle(
        vin=data['vin'].upper(),
        manufacturer_name=data['manufacturer_name'],
        description=data['description'],
        horse_power=data['horse_power'],
        model_name=data['model_name'],
        model_year=data['model_year'],
        purchase_price=data['purchase_price'],
        fuel_type=data['fuel_type']
    )
    
    db.session.add(vehicle)
    db.session.commit()
    return jsonify(vehicle.to_dict()), 201

# GET /vehicle/{vin} - get one vehicle
@app.route('/vehicle/<vin>', methods=['GET'])
def get_one(vin):
    vehicle = Vehicle.query.filter(Vehicle.vin.ilike(vin)).first()
    if not vehicle:
        return jsonify({'error': 'Not Found'}), 404
    return jsonify(vehicle.to_dict()), 200

# PUT /vehicle/{vin} - update vehicle
@app.route('/vehicle/<vin>', methods=['PUT'])
def update(vin):
    if not request.is_json:
        return jsonify({'error': 'Bad Request'}), 400
    
    try:
        data = request.get_json()
    except:
        return jsonify({'error': 'Bad Request'}), 400
    
    errors = validate(data, required=False)
    if errors:
        return jsonify({'error': 'Unprocessable Entity', 'validation_errors': errors}), 422
    
    vehicle = Vehicle.query.filter(Vehicle.vin.ilike(vin)).first()
    if not vehicle:
        return jsonify({'error': 'Not Found'}), 404
    
    # Update fields if provided
    if 'manufacturer_name' in data:
        vehicle.manufacturer_name = data['manufacturer_name']
    if 'description' in data:
        vehicle.description = data['description']
    if 'horse_power' in data:
        vehicle.horse_power = data['horse_power']
    if 'model_name' in data:
        vehicle.model_name = data['model_name']
    if 'model_year' in data:
        vehicle.model_year = data['model_year']
    if 'purchase_price' in data:
        vehicle.purchase_price = data['purchase_price']
    if 'fuel_type' in data:
        vehicle.fuel_type = data['fuel_type']
    
    db.session.commit()
    return jsonify(vehicle.to_dict()), 200

# DELETE /vehicle/{vin} - delete vehicle
@app.route('/vehicle/<vin>', methods=['DELETE'])
def delete(vin):
    vehicle = Vehicle.query.filter(Vehicle.vin.ilike(vin)).first()
    if not vehicle:
        return jsonify({'error': 'Not Found'}), 404
    
    db.session.delete(vehicle)
    db.session.commit()
    return '', 204

# ============================================================================
# Tests
# ============================================================================

import pytest

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as c:
        with app.app_context():
            db.create_all()
        yield c

@pytest.fixture
def car():
    return {
        'vin': '1HGBH41JXMN109186',
        'manufacturer_name': 'Honda',
        'description': 'Sedan',
        'horse_power': 158,
        'model_name': 'Accord',
        'model_year': 2021,
        'purchase_price': 25000.50,
        'fuel_type': 'Gasoline'
    }

def test_create(client, car):
    r = client.post('/vehicle', json=car)
    assert r.status_code == 201

def test_get_all(client, car):
    client.post('/vehicle', json=car)
    r = client.get('/vehicle')
    assert r.status_code == 200
    assert len(r.json) == 1

def test_get_one(client, car):
    client.post('/vehicle', json=car)
    r = client.get('/vehicle/1HGBH41JXMN109186')
    assert r.status_code == 200

def test_update(client, car):
    client.post('/vehicle', json=car)
    r = client.put('/vehicle/1HGBH41JXMN109186', json={'horse_power': 200})
    assert r.status_code == 200
    assert r.json['horse_power'] == 200

def test_delete(client, car):
    client.post('/vehicle', json=car)
    r = client.delete('/vehicle/1HGBH41JXMN109186')
    assert r.status_code == 204

def test_not_found(client):
    r = client.get('/vehicle/FAKE123456789')
    assert r.status_code == 404

def test_duplicate(client, car):
    client.post('/vehicle', json=car)
    r = client.post('/vehicle', json=car)
    assert r.status_code == 422

def test_missing_field(client, car):
    del car['manufacturer_name']
    r = client.post('/vehicle', json=car)
    assert r.status_code == 422

# ============================================================================
# Run
# ============================================================================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    print("Server running on http://localhost:5050")
    app.run(port=5050, debug=True)

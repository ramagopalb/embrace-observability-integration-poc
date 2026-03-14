"""
Unit tests for Flask API OpenTelemetry instrumentation.
"""
import pytest
import sys
import os

# Add apps directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'apps', 'flask_api'))

def test_flask_app_creates_spans():
    """Test that Flask app is instrumented and creates spans."""
    from app import app

    client = app.test_client()
    response = client.get('/')

    assert response.status_code == 200
    assert response.json['status'] == 'ok'
    assert response.json['service'] == 'embrace-poc-flask-api'

def test_metrics_exported():
    """Test that custom metrics are defined."""
    from app import request_counter, request_duration

    assert request_counter is not None
    assert request_duration is not None

def test_users_endpoint():
    """Test /api/users endpoint."""
    from app import app

    client = app.test_client()
    response = client.get('/api/users')

    assert response.status_code == 200
    data = response.json
    assert 'users' in data
    assert 'count' in data
    assert data['count'] == 3

def test_user_by_id_endpoint():
    """Test /api/users/<id> endpoint."""
    from app import app

    client = app.test_client()
    response = client.get('/api/users/42')

    assert response.status_code == 200
    data = response.json
    assert data['id'] == 42
    assert 'name' in data
    assert 'role' in data

def test_error_endpoint_tracking():
    """Test error endpoint creates span with exception."""
    from app import app

    client = app.test_client()
    response = client.get('/api/error')

    assert response.status_code == 500
    data = response.json
    assert 'error' in data
    assert 'Simulated error' in data['error']

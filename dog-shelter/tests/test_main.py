import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.models import Dog, Sex, Weight, Feeding, Activity
from uuid import uuid4
from datetime import datetime

client = TestClient(app)

def test_create_dog():
    dog_id = str(uuid4())
    response = client.post(
        "/dogs",
        json={
            "id": dog_id,
            "name": "Paco",
            "sex": "Male",
            "birthdate": "2024-01-01T03:00:00.000000",
            "condition": "Healthy",
            "breed": "Labrator",
            "color": "Black",
            "weight": {"mass_kg": 10, "last_measured": "2024-01-01T03:00:00.000000"},
            "feeding": {
                "amount_kg": 0.3,
                "cron_schedule": "0 */6 * * *",
                "last_measured": "2024-01-01T03:00:00.000000",
            },
            "activity": {
                "last_walk": "2024-01-01T03:00:00.000000",
                "cron_schedule": "0 8 * * *",
                "duration_min": 45,
            },
            "is_vaccinated": True,
        },
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Paco"
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_repeated_failed_logins_anomaly():
    event = {
        "user_id": "user123",
        "event_type": "login_failed",
        "source_ip": "192.168.1.10",
        "environment": "local",
        "container_id": "container_001",
        "timestamp": "2026-07-08T12:00:00Z"
    }

    response1 = client.post("/events", json=event)
    response2 = client.post("/events", json=event)
    response3 = client.post("/events", json=event)

    assert response1.status_code == 200
    assert response2.status_code == 200
    assert response3.status_code == 200
    assert response3.json()["anomaly_detected"] is True
    assert response3.json()["anomalies"][0]["anomaly_type"] == "repeated_failed_logins"


def test_suspicious_runtime_event_anomaly():
    event = {
        "user_id": "user999",
        "event_type": "container_shell_exec",
        "source_ip": "10.0.0.5",
        "environment": "docker",
        "container_id": "container_999",
        "timestamp": "2026-07-08T12:05:00Z"
    }

    response = client.post("/events", json=event)

    assert response.status_code == 200
    assert response.json()["anomaly_detected"] is True
    assert response.json()["anomalies"][0]["severity"] == "high"


def test_privileged_container_started_anomaly():
    event = {
        "user_id": "system",
        "event_type": "privileged_container_started",
        "source_ip": "10.0.0.10",
        "environment": "kubernetes",
        "container_id": "container_privileged_001",
        "timestamp": "2026-07-08T12:10:00Z"
    }

    response = client.post("/events", json=event)

    assert response.status_code == 200
    assert response.json()["anomaly_detected"] is True
    assert response.json()["anomalies"][0]["anomaly_type"] == "suspicious_runtime_event"
    assert response.json()["anomalies"][0]["severity"] == "high"
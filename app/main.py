from fastapi import FastAPI
from app.models import SecurityEvent
from app.anomaly_detector import RuleBasedAnomalyDetector

app = FastAPI(
    title="Cloud-Native Security Anomaly Detection API",
    description="Phase 1: local API for security event monitoring and anomaly detection.",
    version="0.1.0",
)

events: list[SecurityEvent] = []
detector = RuleBasedAnomalyDetector()


@app.get("/")
def root():
    return {
        "message": "Cloud-Native Security Anomaly Detection API",
        "phase": "Phase 1 - Local FastAPI API",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/events")
def create_event(event: SecurityEvent):
    events.append(event)
    anomalies = detector.analyze(event)

    return {
        "event_received": True,
        "anomaly_detected": len(anomalies) > 0,
        "anomalies": anomalies,
    }


@app.get("/events")
def list_events():
    return events


@app.get("/anomalies")
def list_anomalies():
    return detector.list_anomalies()

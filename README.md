# Cloud-Native Security Anomaly Detection Platform

Phase 1: Local FastAPI security event monitoring API.

This project will progressively evolve toward cloud-native anomaly detection and runtime security for Docker/Kubernetes environments.

## Current features

- FastAPI backend
- `/health` endpoint
- `/events` endpoint to receive security events
- `/anomalies` endpoint to return suspicious patterns
- Basic rule-based anomaly detection
- Pytest tests

## Roadmap

1. Local FastAPI API
2. Rule-based anomaly detection and tests
3. Dockerize the app
4. Deploy on AWS EC2
5. Export logs to S3
6. Add CloudWatch logs and alarms
7. Add Docker/Kubernetes runtime security events
8. Add ML-based anomaly detection

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate  # Windows PowerShell

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/health
http://127.0.0.1:8000/docs
```

## Run tests

```bash
pytest
```

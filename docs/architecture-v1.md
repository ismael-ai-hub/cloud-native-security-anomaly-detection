# Architecture V1 — Local FastAPI API

```text
Client / Browser / Postman
        ↓
FastAPI API
        ↓
Rule-based anomaly detector
        ↓
In-memory event store
```

## Goal

This first version proves the application logic before moving to AWS.

## AWS mapping later

- FastAPI app → EC2/ECS
- Logs → CloudWatch Logs
- Event export → S3
- Alerts → SNS
- Database → DynamoDB or RDS
- Container runtime events → Docker/Kubernetes/Falco


## 2. `interview-notes.md`

This file is for your future interviews.

Add this:

```markdown
# Interview Notes

## How I explain this project

I am building a cloud-native security anomaly detection platform. The project starts with a local FastAPI backend that receives security events, detects suspicious patterns, and exposes anomalies through an API.

The reason I started locally is to validate the application logic before adding cloud complexity and cost. After the local version works, I will containerize it with Docker, deploy it on AWS, add S3 for log storage, CloudWatch for monitoring, and later integrate Docker/Kubernetes runtime security events.

## Why this project is relevant to cloud engineering

This project demonstrates:

- backend API design;
- cloud migration planning;
- security monitoring;
- logging and observability;
- containerization;
- AWS deployment;
- cost awareness;
- progressive architecture design.

## First technical challenge solved

When running Pytest, I received:

```text
ModuleNotFoundError: No module named 'app'

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
I fixed it by adding a pytest.ini file with:
[pytest]
pythonpath = .

This allowed Pytest to correctly find the application package.
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

2026-07-09

## Why I started with rule-based detection

I started with rule-based anomaly detection because it is explainable, testable, and easy to validate. For a security platform, explainability is important because analysts need to understand why an alert was generated.

Later, I plan to add machine learning-based anomaly detection after the event collection and logging pipeline becomes stable.


NOTE: This is important because in an interview, if someone asks “Why not AI immediately?”, your answer will be strong.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Docker milestone

I containerized the application to make it portable and cloud-ready.

This allows the same FastAPI application to run consistently on:

- my local machine;
- an EC2 instance;
- ECS Fargate;
- Kubernetes in a later phase.

This is important because cloud engineering often involves packaging applications into containers and deploying them across different environments.
Wednesday, 8th july 2026 

# Project Journal

## Project objective

The objective of this project is to build a cloud-native security anomaly detection platform that starts as a local FastAPI API and progressively evolves toward AWS cloud deployment, Docker containerization, and Kubernetes runtime security.

The long-term goal is to demonstrate practical skills for a Cloud Engineer / Cloud Security / DevSecOps role.

## Phase 1 — Local FastAPI API

### What I built

I created a FastAPI backend with the following endpoints:

- `GET /health`
- `POST /events`
- `GET /events`
- `GET /anomalies`

The API receives security events and applies basic rule-based anomaly detection.

### Current anomaly detection rules

The first rules detect:

- repeated failed login attempts;
- suspicious container runtime events;
- high event volume from the same container.

### Validation

I tested the API locally using FastAPI Swagger documentation at `/docs`.

I also added automated tests with Pytest. The tests passed successfully:

```text
3 passed

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Notes:

What I learned:
How to structure a FastAPI backend project.
How to expose REST API endpoints.
How to model security events.
How to implement basic anomaly detection logic.
How to validate the application using automated tests.
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

2026-07-09

## Phase 1B — Improved anomaly detection rules

I extended the anomaly detection logic to include more cloud-native runtime security events:

- privileged container started;
- unexpected process execution;
- sensitive file access;
- shell execution inside a container;
- privilege escalation.

These events are relevant for Docker and Kubernetes runtime security because they can indicate suspicious behavior inside a containerized environment.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Phase 2 — Dockerized FastAPI application

I containerized the FastAPI security anomaly detection API using Docker.

The Docker image packages the application code, dependencies, and Uvicorn server into a portable runtime environment.

I successfully built the Docker image:

```bash
docker build -t cloud-security-api:0.1 .


Then I ran the container locally:

docker run -p 8000:8000 cloud-security-api:0.1


The API was successfully accessible on:

http://127.0.0.1:8000/health

This confirms that the application can run consistently outside the local Python virtual environment.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### Docker image validation

I verified that the Docker image was successfully created locally.

Image name:

```text
cloud-security-api:0.1

This confirms that the FastAPI anomaly detection API can be packaged as a container image and prepared for deployment on cloud platforms such as EC2, ECS, or Kubernetes.
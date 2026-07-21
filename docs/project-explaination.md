
## 2. `interview-notes.md`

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


--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Docker milestone

I containerized the application to make it portable and cloud-ready.

This allows the same FastAPI application to run consistently on:

- my local machine;
- an EC2 instance;
- ECS Fargate;
- Kubernetes in a later phase.

This is important because cloud engineering often involves packaging applications into containers and deploying them across different environments.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

2026-07-10

## EC2 deployment milestone

I deployed my Dockerized FastAPI API on an Amazon EC2 instance.

The deployment process included:

- creating an EC2 instance;
- configuring a security group;
- connecting by SSH using a private key;
- fixing private key permissions on Windows;
- installing Docker on Amazon Linux 2023;
- cloning the GitHub repository;
- building the Docker image on EC2;
- running the container;
- exposing the application on port 8000.

This gave me practical experience with EC2, SSH, security groups, Docker deployment, and basic cloud networking.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## S3 export milestone

I implemented an S3 export feature to store collected security events in cloud object storage.

Instead of using AWS access keys in the code, I attached an IAM role to the EC2 instance and granted least-privilege permissions to write to the project S3 bucket.

This demonstrates practical understanding of:

- IAM roles for EC2;
- least-privilege access;
- S3 object storage;
- cloud log/event storage;
- secure credential management;
- application-to-AWS service integration.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


## CloudWatch logging milestone

I added CloudWatch logging to improve operational visibility.

The Docker container logs from the FastAPI application are sent to CloudWatch Logs using the CloudWatch Agent installed on EC2.

This demonstrates that the project is not only deployed, but also observable. In cloud engineering, monitoring and logging are essential for troubleshooting, reliability, cost control, and production readiness.
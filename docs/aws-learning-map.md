
## 3. `aws-learning-map.md`

This connects your project to AWS Solutions Architect Associate.

Add this:

```markdown
# AWS Learning Map

This project is designed to help me prepare for the AWS Certified Solutions Architect Associate certification while building a job-ready cloud portfolio project.

## Current phase: Local application

AWS concepts indirectly prepared:

- application architecture;
- API design;
- security event modeling;
- logging concepts;
- reliability through automated tests.

## Next AWS phases

### EC2

I will deploy the API to an EC2 instance to learn:

- AMI;
- user data;
- security groups;
- public IP;
- SSH;
- EBS;
- IAM role for EC2.

### S3

I will export logs/events to S3 to learn:

- bucket creation;
- encryption at rest;
- IAM least privilege;
- lifecycle policies;
- storage classes.

### CloudWatch

I will add monitoring to learn:

- logs;
- metrics;
- alarms;
- operational visibility.

### IAM

I will use IAM roles instead of hardcoded access keys to learn:

- least privilege;
- temporary credentials;
- secure AWS access patterns.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Docker and AWS mapping

The Dockerized version prepares the project for future AWS services:

- EC2: run the container manually on a virtual server;
- ECS Fargate: run the container without managing servers;
- ECR: store Docker images in AWS;
- EKS: run the container in Kubernetes later.

This phase connects the project to cloud-native deployment patterns.

## 5. `security-decisions.md`

# Security Decisions

## Decision 1 — Start with security event modeling

The project begins by defining security events such as:

- failed login;
- privilege escalation;
- shell execution inside a container;
- sensitive file access;
- unusual container activity.

This allows the platform to focus on security monitoring from the beginning.

## Decision 2 — Use rule-based detection before machine learning

I started with rule-based detection because it is explainable, testable, and easier to validate.

Machine learning will be added later after event collection and logging are stable.

## Decision 3 — Avoid AWS access keys in the application

When the application is deployed to AWS, it should use IAM roles instead of hardcoded access keys.

This follows AWS security best practices and reduces the risk of credential leakage.

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Decision — Use IAM role instead of AWS access keys

For S3 export, the application uses the IAM role attached to the EC2 instance.

I avoided hardcoding AWS access keys in the source code or environment files.

This reduces the risk of credential leakage and follows AWS security best practices.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Decision — Use IAM role for CloudWatch logging

The EC2 instance uses an IAM role with CloudWatch permissions instead of static AWS credentials.

This follows the same secure access pattern used for S3 export.

I also configured a 1-week CloudWatch log retention policy to reduce unnecessary storage and control costs.
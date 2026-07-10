
## 5. `security-decisions.md`

Add this:

```markdown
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
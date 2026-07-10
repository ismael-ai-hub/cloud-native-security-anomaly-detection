# Troubleshooting Notes

## Issue 1 — Pytest could not find the app module

### Problem

When I ran:

pytest

I got:
ModuleNotFoundError: No module named 'app'

Cause

Pytest was not resolving the project root as part of the Python path.

Solution

I created a pytest.ini file in the project root:
[pytest]
pythonpath = .

After that, the tests passed successfully.

Lesson learned

Project structure and Python import paths are important for maintainable backend applications and CI/CD pipelines.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

2026-07-10

## Issue 2 — SSH connection timed out

### Problem

When I tried to SSH into the EC2 instance, the connection timed out.

### Cause

The security group allowed SSH only from a previous public IP address. After switching networks, my public IP changed.

### Solution

I updated the EC2 security group SSH inbound rule to allow my current IP address.

### Lesson learned

When using `My IP` in a security group, the rule may need to be updated if the network changes.

## Issue 3 — Unprotected private key file on Windows

### Problem

SSH refused to use my `.pem` private key and showed:

WARNING: UNPROTECTED PRIVATE KEY FILE!
Permissions are too open.


Cause

The private key file was accessible by broader Windows user groups.

Solution

I moved the key to the .ssh folder and restricted permissions using icacls.

Lesson learned

SSH private keys must be readable only by the current user. This protects the EC2 instance from unauthorized access.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## EC2 SSH Troubleshooting Checklist

### 1. Verify instance state

The instance must be running and status checks must pass.

### 2. Verify public IP

Use the EC2 public IPv4 address for SSH, not the private IPv4 address.

### 3. Verify security group

SSH must allow port 22 from my current public IP.

### 4. Test port connectivity from Windows

in PowerShell:
Test-NetConnection PUBLIC_IP -Port 22


5. Connect using SSH
ssh -i "$env:USERPROFILE\.ssh\api-key.pem" ec2-user@PUBLIC_IP

6. Fix private key permissions on Windows
icacls "$env:USERPROFILE\.ssh\api-key.pem" /inheritance:r
icacls "$env:USERPROFILE\.ssh\api-key.pem" /remove:g "Authenticated Users" "Users" "Everyone" "BUILTIN\Users" "BUILTIN\Utilisateurs"
icacls "$env:USERPROFILE\.ssh\api-key.pem" /grant:r "$($env:USERNAME):R"

7. Lesson learned

Most EC2 SSH issues come from security groups, public IP changes, wrong username, wrong key, or private key file permissions.
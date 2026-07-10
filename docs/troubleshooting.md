# Troubleshooting Notes

## Issue 1 — Pytest could not find the app module

### Problem

When I ran:

```bash
pytest

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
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

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# TestPilot

Automated REST API testing framework built with Python, FastAPI, and Pytest.

## Overview

TestPilot demonstrates automated API validation using a mock e-commerce service. It focuses on positive and negative testing, input validation, boundary value analysis, regression testing, and continuous integration.

## Features

- Mock REST API for product lookup and order creation
- Positive and negative API test cases
- HTTP status code validation (200, 201, 404, 409, 422)
- Boundary value and parameterized testing
- Automated HTML test reports
- Code coverage analysis
- GitHub Actions CI pipeline

## Tech Stack

- Python 3.14
- FastAPI / Pydantic
- Pytest
- HTTPX / FastAPI TestClient
- pytest-html
- pytest-cov
- GitHub Actions

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| GET | /products/{sku} | Product lookup |
| POST | /orders | Validate and accept orders |

The API is a mock service. Orders are not persisted and inventory is not decremented.

## Test Results

- 14 automated test cases passed
- 100% statement coverage for main.py (22 statements)
- Intentional off-by-one bug successfully detected during development
- CI pipeline configured for push and pull request events

100% statement coverage does not guarantee bug-free software or complete branch coverage.

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the API:

```bash
python -m uvicorn main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Run Automated Tests

```bash
python -m pytest -v
```

Generate HTML and coverage reports:

```bash
python -m pytest -v \
  --html=reports/test-report.html \
  --self-contained-html \
  --cov=main \
  --cov-report=html:reports/coverage
```

## CI/CD

GitHub Actions runs the automated tests and uploads HTML test reports as downloadable workflow artifacts.

## Future Improvements

- Persistent inventory and order storage
- Stateful integration tests
- API performance testing
- Additional branch and security-focused test cases

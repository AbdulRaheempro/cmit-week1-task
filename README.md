# Intake API — Typed, Async Ingestion & Triage Microservice

A FastAPI-based microservice for validating and asynchronously processing batches of intake records.

## Features

- Typed request and response validation using Pydantic.
- Email validation and rejection of unexpected fields.
- Asynchronous concurrent batch processing.
- Configurable maximum batch size.
- Request ID generation and propagation through response headers.
- Structured JSON logging.
- Health check endpoint.
- Automated API tests using Pytest.

## Technology Stack

- Python 3.11
- FastAPI
- Pydantic v2
- Pydantic Settings
- Uvicorn
- Pytest
- HTTPX

## Project Structure

```text
practice-task/
├── app/
│   ├── services/
│   │   └── intake_service.py
│   ├── config.py
│   ├── main.py
│   └── schemas.py
├── tests/
│   └── test_api.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd practice-task
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root using `.env.example` as a reference.

Example:

```env
APP_NAME=intake-api
APP_ENV=development
MAX_BATCH_SIZE=10
```

Do not commit your actual `.env` file.

## Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check and uptime |
| POST | `/v1/intake/batch` | Submit a batch of intake records |

### Batch Intake Example

**Request:**

```json
[
  {
    "name": "Ali",
    "email": "ali@example.com",
    "message": "I need information."
  },
  {
    "name": "Ahmed",
    "email": "ahmed@example.com",
    "message": "I need support."
  }
]
```

**Response example:**

```json
{
  "request_id": "generated-request-id",
  "status": "completed",
  "total_received": 2,
  "successful": 2,
  "failed": 0
}
```

The API also returns the request ID in the `X-Request-ID` response header. Clients can provide their own request ID through the same request header.

## Run Tests

Execute the test suite:

```bash
python -m pytest -q
```

The tests cover health checks, batch submissions, input validation, batch limits, and request ID handling.

## Note

The current intake processor simulates asynchronous processing and occasional processing failures. It is intended as a microservice learning and development task, not a production-connected intake system.
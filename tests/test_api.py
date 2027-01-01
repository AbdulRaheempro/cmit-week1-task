from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_batch_submission():
    response = client.post(
        "/v1/intake/batch",
        json=[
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
    )

    assert response.status_code == 200
    assert response.json()["total_received"] == 2
    assert response.json()["successful"] + response.json()["failed"] == 2



def test_batch_rejects_invalid_email():
    response = client.post(
        "/v1/intake/batch",
        json=[
            {
                "name": "Ali",
                "email": "not-an-email",
                "message": "I need information."
            }
        ]
    )

    assert response.status_code == 422

def test_batch_rejects_extra_fields():
    response = client.post(
        "/v1/intake/batch",
        json=[
            {
                "name": "Ali",
                "email": "ali@example.com",
                "message": "I need information.",
                "age": 25
            }
        ]
    )

    assert response.status_code == 422

def test_batch_rejects_empty_list():
    response = client.post(
        "/v1/intake/batch",
        json=[]
    )

    assert response.status_code == 422



def test_batch_rejects_too_many_items():
    items = [
        {
            "name": f"User{i}",
            "email": f"user{i}@example.com",
            "message": "I need information."
        }
        for i in range(11)
    ]

    response = client.post(
        "/v1/intake/batch",
        json=items
    )

    assert response.status_code == 422

def test_request_id_is_generated():
    response = client.post(
        "/v1/intake/batch",
        json=[
            {
                "name": "Ali",
                "email": "ali@example.com",
                "message": "I need information."
            }
        ]
    )

    assert response.status_code == 200
    assert response.headers["X-Request-ID"]
    assert response.json()["request_id"] == response.headers["X-Request-ID"]


def test_request_id_is_preserved():
    request_id = "test-request-123"

    response = client.post(
        "/v1/intake/batch",
        headers={"X-Request-ID": request_id},
        json=[
            {
                "name": "raheem",
                "email": "raheem@example.com",
                "message": "I need support."
            }
        ]
    )

    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == request_id
    assert response.json()["request_id"] == request_id


def test_batch_rejects_short_message_after_stripping():
    response = client.post(
        "/v1/intake/batch",
        json=[
            {
                "name": "Ali",
                "email": "ali@example.com",
                "message": "    a"
            }
        ]
    )

    assert response.status_code == 422

def test_request_id_is_added_to_validation_error():
    response = client.post(
        "/v1/intake/batch",
        json=[
            {
                "name": "Ali",
                "email": "invalid-email",
                "message": "I need information."
            }
        ]
    )

    assert response.status_code == 422
    assert response.headers.get("X-Request-ID")

from fastapi.testclient import TestClient
from app.main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Task Management API"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Learn GitHub Actions",
            "description": "Build CI pipeline",
            "completed": False
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn GitHub Actions"


def test_get_tasks():
    client.post(
        "/tasks",
        json={
            "title": "Learn FastAPI",
            "description": "Build REST API"
        }
    )

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_delete_missing_task():
    response = client.delete("/tasks/999")
    assert response.status_code == 404

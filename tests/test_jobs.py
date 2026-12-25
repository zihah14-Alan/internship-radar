from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_jobs():
    response = client.get("/jobs")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "company" in data[0]
    assert "title" in data[0]
    assert "url" in data[0]
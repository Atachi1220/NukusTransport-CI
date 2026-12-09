
from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_routes():
    client = app.test_client()
    response = client.get("/api/routes")
    assert response.status_code == 200

def test_transport_count():
    client = app.test_client()
    response = client.get("/api/routes")
    data = response.get_json()
    assert len(data) == 3


from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Nukus Transport" in response.data


def test_routes():
    client = app.test_client()
    response = client.get("/api/routes")
    assert response.status_code == 200


def test_transport_count():
    client = app.test_client()
    response = client.get("/api/routes")
    data = response.get_json()
    assert len(data) == 3


def test_search_aeroport():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"searchBus" in response.data


def test_search_universitet():
    client = app.test_client()
    response = client.get("/api/routes")
    data = response.get_json()

    found = [
        bus for bus in data
        if "universitet" in bus["start"].lower()
        or "universitet" in bus["end"].lower()
    ]

    assert len(found) == 1
    assert found[0]["number"] == "3"


def test_search_aeroport_route():
    client = app.test_client()
    response = client.get("/api/routes")
    data = response.get_json()

    found = [
        bus for bus in data
        if "aeroport" in bus["start"].lower()
        or "aeroport" in bus["end"].lower()
    ]

    assert len(found) == 1
    assert found[0]["number"] == "2"

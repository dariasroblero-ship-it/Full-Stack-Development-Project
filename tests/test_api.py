import pytest

sample_driver = {
    "name": "Max Verstappen",
    "age": 28,
    "team": "Red Bull Racing",
    "country": "Netherlands",
    "image_url": "https://example.com/verstappen.jpg",
}

@pytest.fixture
def create_sample_driver(client):
    response = client.post("/drivers/", json=sample_driver)
    assert response.status_code == 201
    return response.json()

def test_create_driver(client):
    response = client.post("/drivers", json=sample_driver)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == sample_driver["name"]
    assert data["age"] == sample_driver["age"]
    assert data["team"] == sample_driver["team"]
    assert data["country"] == sample_driver["country"]
    assert "id" in data


def test_read_all_drivers(client):
    client.post("/drivers", json=sample_driver)
    response = client.get("/drivers")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["name"] == sample_driver["name"]


def test_read_one_driver(client):
    created = client.post("/drivers", json=sample_driver).json()
    driver_id = created["id"]

    response = client.get(f"/drivers/{driver_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == driver_id
    assert data["team"] == sample_driver["team"]


def test_update_driver(client):
    created = client.post("/drivers", json=sample_driver).json()
    driver_id = created["id"]

    updated_payload = {
        **sample_driver,
        "team": "Aston Martin",
        "age": 29,
    }
    response = client.put(f"/drivers/{driver_id}", json=updated_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == driver_id
    assert data["team"] == "Aston Martin"
    assert data["age"] == 29


def test_delete_driver(client):
    created = client.post("/drivers", json=sample_driver).json()
    driver_id = created["id"]

    delete_resp = client.delete(f"/drivers/{driver_id}")
    assert delete_resp.status_code == 204

    get_resp = client.get(f"/drivers/{driver_id}")
    assert get_resp.status_code == 404
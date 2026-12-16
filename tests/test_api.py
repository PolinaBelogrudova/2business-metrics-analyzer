import pytest
from fastapi.testclient import TestClient

from src.api.main import app


@pytest.fixture
def client(uow, monkeypatch):
    import src.api.main as main_module
    monkeypatch.setattr(main_module, "UnitOfWork", lambda: uow)
    return TestClient(app)


def sale_payload(**overrides):
    data = {
        "sale_date": "2026-01-15",
        "month": "2026-01",
        "revenue": "150000.00",
        "cost": "80000.00",
        "orders_count": 45,
        "user_id": 3,
        "product_id": 1,
    }
    data.update(overrides)
    return data


def test_create_sale_endpoint(client):
    r = client.post("/sales", json=sale_payload())
    assert r.status_code == 201
    assert r.json()["revenue"] == "150000.00"


def test_create_sale_validation_error(client):
    r = client.post("/sales", json=sale_payload(revenue="-1.00"))
    assert r.status_code == 422


def test_get_sale_not_found(client):
    r = client.get("/sales/999999")
    assert r.status_code == 404


def test_list_sales(client):
    client.post("/sales", json=sale_payload())
    r = client.get("/sales", params={"month": "2026-01"})
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_update_sale_endpoint(client):
    created = client.post("/sales", json=sale_payload()).json()
    r = client.put(f"/sales/{created['id']}", json={"revenue": "200000.00"})
    assert r.status_code == 200
    assert r.json()["revenue"] == "200000.00"


def test_delete_sale_endpoint(client):
    created = client.post("/sales", json=sale_payload()).json()
    r = client.delete(f"/sales/{created['id']}")
    assert r.status_code == 204
import pytest

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# 1. Health check
def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# 2. Existing product
def test_get_existing_product():
    response = client.get("/products/SKU-101")

    assert response.status_code == 200
    assert response.json()["name"] == "USB-C Cable"
    assert response.json()["stock"] == 8


# 3. Unknown product
def test_get_unknown_product():
    response = client.get("/products/INVALID")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


# 4. Successful order
def test_create_valid_order():
    response = client.post(
        "/orders",
        json={"sku": "SKU-101", "quantity": 2}
    )

    assert response.status_code == 201
    assert response.json()["status"] == "accepted"
    assert response.json()["quantity"] == 2


# 5. Out-of-stock product
def test_out_of_stock_order():
    response = client.post(
        "/orders",
        json={"sku": "SKU-102", "quantity": 1}
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "Insufficient stock"


# 6. Insufficient inventory
def test_insufficient_inventory():
    response = client.post(
        "/orders",
        json={"sku": "SKU-101", "quantity": 100}
    )

    assert response.status_code == 409


# 7. Invalid quantity
def test_invalid_quantity():
    response = client.post(
        "/orders",
        json={"sku": "SKU-101", "quantity": -1}
    )

    assert response.status_code == 422


# 8. Missing required field
def test_missing_quantity():
    response = client.post(
        "/orders",
        json={"sku": "SKU-101"}
    )

    assert response.status_code == 422
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# 9. Order exactly the available stock
def test_exact_stock_boundary():
    response = client.post(
        "/orders",
        json={"sku": "SKU-101", "quantity": 8}
    )

    assert response.status_code == 201

@pytest.mark.parametrize(
    "quantity, expected_status",
    [
        (7, 201),   # Below stock limit
        (8, 201),   # Exactly at stock limit
        (9, 409),   # Above stock limit
        (0, 422),   # Invalid quantity
    ]
)
def test_order_quantity_boundaries(quantity, expected_status):
    response = client.post(
        "/orders",
        json={
            "sku": "SKU-101",
            "quantity": quantity
        }
    )

    assert response.status_code == expected_status

# 14. Order with an unknown product
def test_order_unknown_product():
    response = client.post(
        "/orders",
        json={"sku": "INVALID", "quantity": 1}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"

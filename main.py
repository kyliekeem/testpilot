from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="TestPilot Mock API")

# Simulated product catalog
PRODUCTS = {
    "SKU-101": {
        "name": "USB-C Cable",
        "price": 12.99,
        "stock": 8
    },
    "SKU-102": {
        "name": "Wireless Mouse",
        "price": 29.99,
        "stock": 0
    }
}


class OrderRequest(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/products/{sku}")
def get_product(sku: str):
    if sku not in PRODUCTS:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {"sku": sku, **PRODUCTS[sku]}


@app.post("/orders", status_code=201)
def create_order(order: OrderRequest):
    product = PRODUCTS.get(order.sku)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if order.quantity > product["stock"]:
        raise HTTPException(
            status_code=409,
            detail="Insufficient stock"
        )

    return {
        "sku": order.sku,
        "quantity": order.quantity,
        "status": "accepted"
    }

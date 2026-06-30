from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)


@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):

    for p in products:
        if p["id"] == product_id:

            for other in products:
                if (
                    other["code"] == product.code
                    and other["id"] != product_id
                ):
                    raise HTTPException(
                        status_code=400,
                        detail="Product code already exists"
                    )

            p.update(product.model_dump())
            return p

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
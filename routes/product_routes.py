from fastapi import APIRouter
from models.product import Product

router = APIRouter(tags=["Products"])

products = []

@router.post("/products")
def create_product(product: Product):
    products.append(product)
    return {"message": "Product Created", "data": product}

@router.get("/products")
def get_products():
    return {"data": products}
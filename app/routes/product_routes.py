# -*- coding: utf-8 -*-
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.models.product import Product as ProductModel
from app.schemas.product_schema import Product

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/products")
def create_product(product: Product, db: Session = Depends(get_db)):
    db_product = ProductModel(name=product.name, price=product.price)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(ProductModel).all()

@router.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    return db.query(ProductModel).filter(ProductModel.id == product_id).first()

@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if product:
        db.delete(product)
        db.commit()
        return {"message": "Produto removido"}

    return {"message": "Produto nao encontrado"}

@router.put("/products/{product_id}")
def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if not db_product:
        return {"message": "Produto nao encontrado"}

    db_product.name = product.name
    db_product.price = product.price

    db.commit()
    db.refresh(db_product)

    return db_product

    
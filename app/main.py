from fastapi import FastAPI
from app.routes import product_routes
from app.database.connection import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(product_routes.router)

@app.get("/")
def home():
    return {"message": "API com banco de dados rodando"}
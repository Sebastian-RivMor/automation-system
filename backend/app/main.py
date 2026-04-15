from fastapi import FastAPI
from app.models.order import Base
from app.db.database import engine
from app.routes.order_routes import router as order_router

app = FastAPI()

app.include_router(order_router)

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "API running"}



from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api_controller import router
from app.infrastructure.database import Base, engine
from app.infrastructure import models


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Warehouse Inventory System",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(router)


@app.get("/")
def root():
    return {"message": "Warehouse Inventory System is running"}

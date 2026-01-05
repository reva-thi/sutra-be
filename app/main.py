from fastapi import FastAPI
from app.routers.batch import router as batch_router

app = FastAPI(title="Agasthin API")

app.include_router(batch_router)

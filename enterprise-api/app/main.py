from fastapi import FastAPI
from app.api.v1.enterprise import router as enterprise_router
from app.core.config import engine, Base

app = FastAPI(title="Enterprise API", version="1.0.0")

@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)

app.include_router(enterprise_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to Enterprise API"}
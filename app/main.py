from fastapi import FastAPI
from app.routers.ai_router import router as ai_router

app = FastAPI()

app.include_router(ai_router, prefix="/ai")
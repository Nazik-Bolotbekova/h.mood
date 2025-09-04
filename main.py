from fastapi import FastAPI

from src.config import settings

from apps.mood.router import router as mood_router

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

app.include_router(mood_router)
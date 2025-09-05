from fastapi import FastAPI

from src.config import settings

from apps.mood.router import router as mood_router

apps = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

apps.include_router(mood_router)
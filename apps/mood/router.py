import os

from fastapi import APIRouter

from openai import response

from apps.mood.dto import SentimentDTO

from src.db.models import Mood

openai = os.getenv('OPENAI_API_KEY')

router = APIRouter(prefix="/mood",tags=['mood'])

@router.get('/analyze',response_model=SentimentDTO)
async def get_sentiment(req: SentimentDTO ) -> Mood:
    model = "deepseek/deepseek-chat-v3.1:free"
    sentiment = response["choices"][0]["message"]["content"]
    return {"text": req.title, "sentiment": sentiment}



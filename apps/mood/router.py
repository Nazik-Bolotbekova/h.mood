import os

from fastapi import APIRouter
from apps.mood.dto import SentimentInDTO, SentimentOutDTO
from apps.mood.service import OpenAIClient


router = APIRouter(prefix="/mood",tags=['mood'])

@router.post('/analyze',response_model=SentimentOutDTO)
async def analyze_text(
        req_body: SentimentInDTO
):
    client = OpenAIClient()
    response = await client.analyze_text(req_body.text)
    sen = response['sentiment']
    adv = response['advice']
    return SentimentOutDTO(text=req_body.text, sentiment=sen, advice=adv)





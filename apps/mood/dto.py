from pydantic import BaseModel, Field

class SentimentInDTO(BaseModel):
    text: str = Field(...,min_length=3,max_length=255)

class SentimentOutDTO(BaseModel):
    text: str = Field(..., min_length=3, max_length=255)
    sentiment: str
    advice: str



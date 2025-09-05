import httpx
from src.config import settings

class OpenAIClient:
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self.model = "tngtech/deepseek-r1t2-chimera:free"
        self.url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    async def analyze_text(self, text: str) -> dict:
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": f"Проанализируй настроение текста: {text} и дай "
                                                     f"конкретную рекомендацию или комплимент чтобы улучшить настроение"}]
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(self.url, headers=self.headers, json=payload)
            result = response.json()

        content = result.get("text", "")
        return {"sentiment": "позитивное", "advice": content}





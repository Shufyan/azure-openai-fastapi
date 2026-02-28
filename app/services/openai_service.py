from openai import AsyncAzureOpenAI
from app.config import settings

class OpenAIService:
    def __init__(self):
        self.client = AsyncAzureOpenAI(
            api_key=settings.AZURE_OPENAI_API_KEY,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            api_version=settings.AZURE_OPENAI_API_VERSION
        )

    async def generate_response(self, prompt: str) -> str:
        response = await self.client.chat.completions.create(
            model=settings.AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=settings.AZURE_OPENAI_MAX_TOKENS,
            temperature=settings.AZURE_OPENAI_TEMPERATURE,
            top_p=settings.AZURE_OPENAI_TOP_P,
            frequency_penalty=settings.AZURE_OPENAI_FREQUENCY_PENALTY,
            presence_penalty=settings.AZURE_OPENAI_PRESENCE_PENALTY
        )
        return response.choices[0].message.content.strip()
from openai import AsyncOpenAI
from src.config import settings

class AIEngine:
    def __init__(self):
        if settings.OPENAI_API_KEY:
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
            self.model_name = "gpt-4o-mini"
        else:
            self.client = AsyncOpenAI(
                base_url=f"{settings.OLLAMA_BASE_URL}/v1",
                api_key="ollama"
            )
            self.model_name = "llama3"

    async def generate_response(self, prompt: str, system_prompt: str = "You are a helpful AI assistant.") -> str:
        try:
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            # Фикс здесь: добавляем, так как choices — это список!
            return response.choices[0].message.content
        except Exception as e:
            return f"Error talking to AI: {str(e)}"


ai_engine = AIEngine()

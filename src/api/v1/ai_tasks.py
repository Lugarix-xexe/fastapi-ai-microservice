from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.core.ai_engine import ai_engine

router = APIRouter(tags=["AI Generation"])


class PromptRequest(BaseModel):
    prompt: str
    system_prompt: str = "You are a helpful AI assistant."


class PromptResponse(BaseModel):
    result: str


@router.post("/generate", response_model=PromptResponse)
async def generate_ai_text(payload: PromptRequest):
    if not payload.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")

    ai_result = await ai_engine.generate_response(
        prompt=payload.prompt,
        system_prompt=payload.system_prompt
    )

    return {"result": ai_result}

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.openai_service import OpenAIService

router = APIRouter()
openai_service = OpenAIService()

class PromptRequest(BaseModel):
    prompt: str

@router.post("/generate")
async def generate_text(request: PromptRequest):
    result = await openai_service.generate_response(request.prompt)
    return {"response": result}
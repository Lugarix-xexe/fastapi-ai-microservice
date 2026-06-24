from fastapi import APIRouter
from src.api.v1.ai_tasks import router as ai_router

api_router = APIRouter()
api_router.include_router(ai_router, prefix="/ai")

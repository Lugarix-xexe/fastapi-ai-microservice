import uvicorn
from fastapi import FastAPI
from src.api.v1.router import api_router
from src.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Production-ready backend for AI Agents",
    version="1.0.0"
)

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/health", tags=["System"])
async def health_check():
    return {"status": "healthy", "service": "active"}

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)

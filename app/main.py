from fastapi import FastAPI
from app.api.v1.health import router as health_router
from app.api.v1.sessions import router as sessions_router
from app.api.v1.context import router as context_router
from app.api.v1.speech import router as speech_router
from app.api.v1.sessions import router as sessions_router
app = FastAPI(
    title="Contextual Speech Intelligence",
    version="0.1.0"
)

app.include_router(health_router, prefix="/api/v1")
app.include_router(sessions_router, prefix="/api/v1")
app.include_router(context_router, prefix="/api/v1")
app.include_router(speech_router, prefix="/api/v1")
app.include_router(sessions_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Backend is running"}

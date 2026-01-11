from fastapi import APIRouter
from pydantic import BaseModel
from app.pipeline.contextual_pipeline import ContextualPipeline

router = APIRouter(tags=["Context"])
pipeline = ContextualPipeline()

class ContextRequest(BaseModel):
    sentence: str

@router.post("/context")
def get_context(request: ContextRequest):
    return pipeline.run(request.sentence)

from fastapi import APIRouter, HTTPException
from app.services.session_service import SessionService
from app.data import session_store
from app.pipeline.contextual_pipeline import ContextualPipeline

router = APIRouter(tags=["Sessions"])
service = SessionService()
pipeline = ContextualPipeline()

@router.post("/sessions")
def create_session():
    session_id = service.create_session()
    return {"session_id": session_id}

@router.delete("/sessions/{session_id}")
def delete_session(session_id: str):
    success = service.delete_session(session_id)
    if not success:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"status": "deleted"}

@router.get("/sessions/{session_id}/contexts")
def get_session_contexts(session_id: str):
    state = session_store.get_state(session_id)
    if state is None:
        raise HTTPException(status_code=404, detail="Session not found")
    texts = state.get("texts", [])
    result = pipeline.run(texts)
    if result["ready"]:
        state["contexts"].append(result["contexts"])
        state["texts"] = []
    return {
        "ready": result["ready"],
        "contexts": state["contexts"]
    }
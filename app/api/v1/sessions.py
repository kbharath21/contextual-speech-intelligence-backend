from fastapi import APIRouter, HTTPException
from app.services.session_service import SessionService

router = APIRouter(tags=["Sessions"])
service = SessionService()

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

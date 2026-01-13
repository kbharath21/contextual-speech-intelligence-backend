from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.data.session_store import session_store

router = APIRouter(tags=["speech"])

class SpeechRequest(BaseModel):
    session_id: str
    text: str

@router.post("/speech")
def imgest_speech(request: SpeechRequest):
    success = session_store.append_text(request.session_id, request.text)
    if not success:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"status": "success"}    
# app/data/session_store.py
import uuid

class SessionStore:
    def __init__(self):
        self._sessions = {}
    
    def create_session(self):
        session_id = str(uuid.uuid4())
        self._sessions[session_id] = {
            "texts": [],
            "contexts": []
        }
        return session_id

    def get_session(self, session_id):
        return self._sessions.get(session_id)
    
    def delete_session(self, session_id):
        if session_id in self._sessions:
            del self._sessions[session_id]
            return True
        return False
    
    def append_text(self, session_id: str, text: str):
        if session_id not in self._sessions:
            return False
        state = self._sessions[session_id]
        state["texts"].append(text)
        return True

session_store = SessionStore()
from app.data.session_store import session_store

class SessionService:
    def create_session(self):
        return session_store.create_session()

    def delete_session(self, session_id: str):
        return session_store.delete_session(session_id)

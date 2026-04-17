from sqlalchemy.orm import Session
from app.repository import log_repository as repo
from app.models import sql_models as m


class LogService:
    def __init__(self, db: Session):
        self.db = db

    def log_event(self, level: str, message: str, user_id=None, context=None):
        log_entry = m.Log(level=level, message=message, user_id=user_id, context=context)
        return repo.add(self.db, log_entry)

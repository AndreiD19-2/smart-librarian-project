from sqlalchemy.orm import Session
from app.repository import message_repository as repo
from app.models import sql_models as m


class MessageService:
    def __init__(self, db: Session):
        self.db = db

    def add_message(self, data: dict):
        message = m.Message(**data)
        return repo.add(self.db, message)

    def list_for_conversation(self, conversation_id):
        return repo.list_for_conversation(self.db, conversation_id)

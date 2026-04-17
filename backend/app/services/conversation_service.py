from sqlalchemy.orm import Session
from app.repository import conversation_repository as repo
from app.models import sql_models as m


class ConversationService:
    def __init__(self, db: Session):
        self.db = db

    def create_conversation(self, data: dict):
        conversation = m.Conversation(**data)
        return repo.add(self.db, conversation)

    def get_conversation(self, conversation_id):
        return repo.get_by_id(self.db, conversation_id)

    def list_user_conversations(self, user_id):
        return repo.list_for_user(self.db, user_id)

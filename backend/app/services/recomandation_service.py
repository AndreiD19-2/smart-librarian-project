from sqlalchemy.orm import Session
from app.repository import recommendation_repository as repo
from app.models import sql_models as m


class RecommendationService:
    def __init__(self, db: Session):
        self.db = db

    def add_recommendation(self, data: dict):
        recommendation = m.Recommendation(**data)
        return repo.add(self.db, recommendation)

    def list_for_conversation(self, conversation_id):
        return repo.list_for_conversation(self.db, conversation_id)

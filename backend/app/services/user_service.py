from sqlalchemy.orm import Session
from app.repository import user_repository as repo
from app.models import sql_models as m


class UserService:
    def __init__(self, db: Session):
        self.db = db

    def list_users(self):
        return repo.list_users(self.db)

    def get_user(self, user_id):
        return repo.get_by_id(self.db, user_id)

    def get_user_by_email(self, email: str):
        return repo.get_by_email(self.db, email)

    def create_user(self, data: dict):
        user = m.User(**data)
        return repo.add(self.db, user)

    def delete_user(self, user_id):
        user = repo.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        repo.delete(self.db, user)

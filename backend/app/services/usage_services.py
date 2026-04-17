from sqlalchemy.orm import Session
from app.repository import usage_repository as repo
from app.models import sql_models as m
from datetime import date


class UsageService:
    def __init__(self, db: Session):
        self.db = db

    def get_usage(self, user_id, start: date, end: date):
        return repo.get_usage(self.db, user_id, start, end)

    def add_usage(self, data: dict):
        usage = m.UsageCounter(**data)
        return repo.add(self.db, usage)

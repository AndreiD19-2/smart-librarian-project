from sqlalchemy.orm import Session
from app.repository import billing_repository as repo
from app.models import sql_models as m


class BillingService:
    def __init__(self, db: Session):
        self.db = db

    def list_active_plans(self):
        return repo.list_active(self.db)

    def get_plan(self, plan_id: str):
        return repo.get_by_id(self.db, plan_id)

    def get_plan_by_code(self, code: str):
        return repo.get_by_code(self.db, code)

    def create_plan(self, plan_data: dict):
        plan = m.BillingPlan(**plan_data)
        return repo.add(self.db, plan)

    def update_plan(self, plan_id: str, **fields):
        plan = repo.get_by_id(self.db, plan_id)
        if not plan:
            raise ValueError("Plan not found")
        return repo.update(self.db, plan, **fields)

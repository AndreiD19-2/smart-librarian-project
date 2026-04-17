from sqlalchemy.orm import Session
from app.repository import user_repository, billing_repository
from app.core.security import hash_password


class AdminService:
    def __init__(self, db: Session):
        self.db = db

    # === USERS ===
    def list_users(self):
        return user_repository.list_users(self.db)

    def update_user(self, user_id: str, data: dict):
        user = user_repository.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")

        update_fields = {}
        if "name" in data:
            update_fields["name"] = data["name"]
        if "role" in data:
            update_fields["role"] = data["role"]
        if "password" in data and data["password"]:
            update_fields["password_hash"] = hash_password(data["password"])

        for key, value in update_fields.items():
            setattr(user, key, value)

        self.db.commit()
        self.db.refresh(user)
        return user

    def delete_user(self, user_id: str):
        user = user_repository.get_by_id(self.db, user_id)
        if not user:
            raise ValueError("User not found")
        user_repository.delete(self.db, user)
        self.db.commit()

    # === BILLING PLANS ===
    def list_billing_plans(self):
        return billing_repository.list_active(self.db)

    def create_billing_plan(self, data: dict):
        required = ["code", "name", "period", "price_cents", "currency"]
        if any(k not in data for k in required):
            raise ValueError("Missing required fields")

        from app.models.sql_models import BillingPlan
        plan = BillingPlan(
            code=data["code"],
            name=data["name"],
            period=data["period"],
            price_cents=int(data["price_cents"]),
            currency=data["currency"],
            limits_json=str(data.get("limits", {})),
            features_json=str(data.get("features", {})),
            is_active=True,
        )
        return billing_repository.add(self.db, plan)

    def update_billing_plan(self, plan_id: str, data: dict):
        plan = billing_repository.get_by_id(self.db, plan_id)
        if not plan:
            raise ValueError("Plan not found")

        updated = billing_repository.update(self.db, plan, **data)
        self.db.commit()
        return updated

    def deactivate_billing_plan(self, plan_id: str):
        plan = billing_repository.get_by_id(self.db, plan_id)
        if not plan:
            raise ValueError("Plan not found")

        plan.is_active = False
        self.db.commit()
        self.db.refresh(plan)
        return {"message": f"Billing plan '{plan.name}' deactivated"}

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import require_admin
from app.models import schema as s
from app.services.admin_service import AdminService

router = APIRouter(prefix="/admin", tags=["Admin"])


# === USERS MANAGEMENT ===
@router.get("/users", response_model=list[s.UserOut], dependencies=[Depends(require_admin)])
def list_users(db: Session = Depends(get_db)):
    return AdminService(db).list_users()


@router.put("/users/{user_id}", dependencies=[Depends(require_admin)])
def update_user(user_id: str, data: dict, db: Session = Depends(get_db)):
    try:
        return AdminService(db).update_user(user_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/users/{user_id}", dependencies=[Depends(require_admin)])
def delete_user(user_id: str, db: Session = Depends(get_db)):
    try:
        AdminService(db).delete_user(user_id)
        return {"message": "User deleted successfully."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# === BILLING MANAGEMENT ===
@router.get("/plans", dependencies=[Depends(require_admin)])
def list_billing_plans(db: Session = Depends(get_db)):
    return AdminService(db).list_billing_plans()


@router.post("/plans", dependencies=[Depends(require_admin)])
def create_billing_plan(data: dict, db: Session = Depends(get_db)):
    try:
        return AdminService(db).create_billing_plan(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/plans/{plan_id}", dependencies=[Depends(require_admin)])
def update_billing_plan(plan_id: str, data: dict, db: Session = Depends(get_db)):
    try:
        return AdminService(db).update_billing_plan(plan_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/plans/{plan_id}", dependencies=[Depends(require_admin)])
def deactivate_billing_plan(plan_id: str, db: Session = Depends(get_db)):
    try:
        return AdminService(db).deactivate_billing_plan(plan_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

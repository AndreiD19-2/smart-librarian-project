from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.models import schema as s
from app.services.billing_service import BillingService

router = APIRouter(prefix="/billing", tags=["Billing"])

@router.get("/plans", response_model=list[s.BillingPlanOut])
def list_plans(db: Session = Depends(get_db)):
    return BillingService(db).list_active_plans()

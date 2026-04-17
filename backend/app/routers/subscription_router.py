from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user
from app.services.subscription_service import SubscriptionService

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.post("/create")
def create_subscription(plan: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    """Creează sau actualizează abonamentul utilizatorului."""
    service = SubscriptionService(db)
    try:
        return service.create_subscription(current_user.id, plan)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/check")
def check_remaining(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    """Verifică dacă utilizatorul mai are încercări disponibile."""
    service = SubscriptionService(db)
    allowed = service.can_use_feature(current_user.id)
    if not allowed:
        raise HTTPException(status_code=403, detail="Ai atins limita maximă a abonamentului.")
    return {"message": "Acces permis."}


@router.post("/consume")
def consume_attempt(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    """Consumă o încercare din abonament."""
    service = SubscriptionService(db)
    try:
        return service.consume_attempt(current_user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

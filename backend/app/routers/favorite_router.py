from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user
from app.models import schema as s
from app.services.favorite_service import FavoriteService

router = APIRouter(prefix="/favorites", tags=["Favorites"])

@router.get("/", response_model=list[s.FavoriteOut])
def list_favorites(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return FavoriteService(db).list_user_favorites(current_user.id)

@router.post("/", response_model=s.FavoriteOut)
def add_favorite(data: s.FavoriteCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return FavoriteService(db).add_favorite(current_user.id, data.book_title)

@router.delete("/{title}")
def delete_favorite(title: str, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    FavoriteService(db).remove_favorite(current_user.id, title)
    return {"detail": "Favorite deleted"}

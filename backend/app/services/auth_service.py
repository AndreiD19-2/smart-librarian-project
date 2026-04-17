# app/services/auth_service.py
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from uuid import uuid4

from app.repository import auth_repository
from app.models import sql_models as m
from app.core.security import hash_password, verify_password, create_access_token


class AuthService:
    def __init__(self, db: Session):
        self.db = db

    # 🔹 Înregistrare
    def register(self, email: str, name: str, password: str, role: str = "user"):
        existing = auth_repository.get_by_email(self.db, email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Emailul este deja folosit."
            )

        user = m.User(
            email=email,
            name=name,
            password_hash=hash_password(password),
            role=role,
        )
        auth_repository.add(self.db, user)
        self.db.commit()
        self.db.refresh(user)
        return user

    # 🔹 Autentificare
    def login_user(self, email: str, password: str):
        user = auth_repository.get_by_email(self.db, email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email sau parolă incorectă."
            )

        token = create_access_token(sub=str(user.id), role=user.role)
        return {
            "access_token": token,
            "token_type": "bearer",
            "role": user.role,
        }

    # 🔹 Returnează profilul curent
    def get_profile(self, user: m.User):
        return {
            "id": str(user.id),
            "email": user.email,
            "name": user.name,
            "role": user.role,
            "created_at": str(user.created_at),
        }

    # 🔹 Inițiază resetarea parolei (creează token)
    def start_password_reset(self, email: str):
        user = auth_repository.get_by_email(self.db, email)
        if not user:
            raise HTTPException(status_code=404, detail="Utilizator inexistent.")

        reset = m.PasswordReset(
            user_id=user.id,
            token=str(uuid4()),
            expires_at=datetime.utcnow() + timedelta(hours=1),
            used=False,
        )
        self.db.add(reset)
        self.db.commit()
        return {"message": "Emailul de resetare a fost generat.", "token": reset.token}

    # 🔹 Confirmă resetarea parolei
    def reset_password(self, token: str, new_password: str):
        reset = (
            self.db.query(m.PasswordReset)
            .filter(m.PasswordReset.token == token, m.PasswordReset.used == False)
            .first()
        )
        if not reset or reset.expires_at < datetime.utcnow():
            raise HTTPException(status_code=400, detail="Token invalid sau expirat.")

        user = auth_repository.get_by_id(self.db, reset.user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Utilizator inexistent.")

        user.password_hash = hash_password(new_password)
        reset.used = True
        self.db.commit()

        return {"message": "Parola a fost resetată cu succes."}

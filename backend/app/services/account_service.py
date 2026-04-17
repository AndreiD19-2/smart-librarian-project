from sqlalchemy.orm import Session
from app.repository import user_repository, subscription_repository, usage_repository
from app.core.security import verify_password, hash_password
from datetime import date


class AccountService:
    def __init__(self, db: Session):
        self.db = db

    # === Profil utilizator ===
    def get_profile(self, user):
        """Returnează profilul utilizatorului curent."""
        return {
            "id": str(user.id),
            "email": user.email,
            "name": user.name,
            "role": user.role,
            "created_at": str(user.created_at),
        }

    # === Schimbare parolă ===
    def change_password(self, user, old_password: str, new_password: str):
        """Verifică parola veche și o actualizează cu cea nouă."""
        if not verify_password(old_password, user.password_hash):
            raise ValueError("Parola veche este incorectă.")

        user.password_hash = hash_password(new_password)
        self.db.commit()
        self.db.refresh(user)
        return {"message": "Parola a fost actualizată cu succes."}

    # === Overview (abonament + consum) ===
    def get_overview(self, user):
        """Returnează informațiile despre abonamentul activ și consum."""
        subscription = subscription_repository.get_active_for_user(self.db, user.id)

        # presupunem că usage se calculează pentru perioada curentă (luna)
        today = date.today()
        start = date(today.year, today.month, 1)
        end = date(today.year, today.month, 28)  # simplificare, se poate folosi calendar.monthrange
        usage = usage_repository.get_usage(self.db, user.id, start, end)

        return {
            "subscription": {
                "status": subscription.status if subscription else "none",
                "provider": subscription.provider if subscription else None,
                "period_end": str(subscription.current_period_end) if subscription else None,
            },
            "usage": {
                "messages_used": usage.messages_used if usage else 0,
                "tts_seconds": usage.tts_seconds if usage else 0,
                "stt_seconds": usage.stt_seconds if usage else 0,
            },
        }

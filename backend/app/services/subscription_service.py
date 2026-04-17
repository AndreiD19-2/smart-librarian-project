from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.repository import subscription_repository, usage_repository
from app.models import sql_models as m


PLAN_LIMITS = {
    "FREE": 5,
    "STANDARD": 50,
    "PREMIUM": None  # sau None pentru nelimitat
}


class SubscriptionService:
    def __init__(self, db: Session):
        self.db = db

    # === Creare abonament ===
    def create_subscription(self, user_id: str, plan_code: str):
        plan_code = plan_code.upper()
        if plan_code not in PLAN_LIMITS:
            raise ValueError("Plan invalid. Alege FREE, STANDARD sau PREMIUM.")

        # dezactivează abonamentele anterioare active/trialing
        active = subscription_repository.get_active_for_user(self.db, user_id)
        if active:
            active.status = "canceled"

        # calculează perioada (1 lună implicit)
        now = datetime.utcnow()
        sub = m.Subscription(
            user_id=user_id,
            plan_id=None,
            provider="internal",
            provider_sub_id=None,
            status="active",
            trial_end=None,
            current_period_start=now,
            current_period_end=now + timedelta(days=30),
            cancel_at_period_end=False,
        )
        self.db.add(sub)
        self.db.commit()
        self.db.refresh(sub)

        # creează în usage table o înregistrare pentru monitorizare
        usage = m.UsageCounter(
            user_id=user_id,
            period_start=sub.current_period_start.date(),
            period_end=sub.current_period_end.date(),
            messages_used=0,
            tts_seconds=0,
            stt_seconds=0,
        )
        self.db.add(usage)
        self.db.commit()

        return {
            "message": f"Abonament {plan_code} activat.",
            "limit": PLAN_LIMITS[plan_code],
            "valid_until": sub.current_period_end,
        }

    # === Monitorizare utilizare ===
    def can_use_feature(self, user_id: str) -> bool:
        sub = subscription_repository.get_active_for_user(self.db, user_id)
        if not sub:
            return False

        plan_name = "FREE"  # fallback
        for k, v in PLAN_LIMITS.items():
            if k.lower() in sub.provider.lower():
                plan_name = k
                break

        usage = usage_repository.get_usage(
            self.db,
            user_id=user_id,
            period_start=sub.current_period_start.date(),
            period_end=sub.current_period_end.date(),
        )

        limit = PLAN_LIMITS.get(plan_name)
        if limit is None:
            return True  # nelimitat

        return usage.messages_used < limit

    # === Consumă 1 încercare ===
    def consume_attempt(self, user_id: str):
        sub = subscription_repository.get_active_for_user(self.db, user_id)
        if not sub:
            raise ValueError("Nu există abonament activ.")

        usage = usage_repository.get_usage(
            self.db,
            user_id=user_id,
            period_start=sub.current_period_start.date(),
            period_end=sub.current_period_end.date(),
        )

        limit = PLAN_LIMITS.get("FREE", 10)
        for k, v in PLAN_LIMITS.items():
            if k.lower() in sub.provider.lower():
                limit = v
                break

        if limit is not None and usage.messages_used >= limit:
            raise ValueError("Ai atins limita maximă a abonamentului.")

        usage.messages_used += 1
        usage.last_update = datetime.utcnow()
        self.db.commit()

        return {
            "message": "Încercare consumată.",
            "remaining": None if limit is None else limit - usage.messages_used,
        }

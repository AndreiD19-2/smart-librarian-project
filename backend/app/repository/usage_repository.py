from datetime import date
from typing import Optional
from uuid import UUID

from sqlalchemy.orm import Session

from app.models import sql_models as m


def get_usage(
    db: Session,
    user_id: UUID | str,
    period_start: date,
    period_end: date,
) -> Optional[m.UsageCounter]:
    return (
        db.query(m.UsageCounter)
        .filter(
            m.UsageCounter.user_id == user_id,
            m.UsageCounter.period_start == period_start,
            m.UsageCounter.period_end == period_end,
        )
        .first()
    )


def add(db: Session, usage: m.UsageCounter) -> m.UsageCounter:
    db.add(usage)
    db.flush()
    db.refresh(usage)
    return usage
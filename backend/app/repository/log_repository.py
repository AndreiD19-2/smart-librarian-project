from sqlalchemy.orm import Session

from app.models import sql_models as m


def add(db: Session, log: m.Log) -> m.Log:
    db.add(log)
    db.flush()
    db.refresh(log)
    return log
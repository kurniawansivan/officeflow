from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db import models as m


def get_user_by_email(db: Session, email: str) -> m.User | None:
    return db.scalars(select(m.User).where(m.User.email == email)).first()

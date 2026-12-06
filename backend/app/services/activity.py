from __future__ import annotations

from sqlalchemy.orm import Session

from app.models import ActivityLog
from app.utils import utcnow

LEARNING_TYPES = {"word_learned", "flashcard", "grammar_quiz", "daily_challenge", "reading", "writing"}


def log_activity(db: Session, user_id: int, activity_type: str, summary: str) -> ActivityLog:
    now = utcnow()
    entry = ActivityLog(
        user_id=user_id,
        activity_type=activity_type,
        summary=summary[:255],
        activity_date=now.date(),
        created_at=now,
    )
    db.add(entry)
    return entry

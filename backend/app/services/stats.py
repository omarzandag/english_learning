from __future__ import annotations

from datetime import timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import (
    ActivityLog,
    DailyChallenge,
    FavoriteWord,
    QuizAttempt,
    ReadingAttempt,
    User,
    UserVocabularyProgress,
    VocabularyWord,
    WritingSubmission,
)
from app.services.activity import LEARNING_TYPES
from app.utils import as_date, utcnow

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]


def _percent(score: int, total: int) -> int:
    if total <= 0:
        return 0
    return round(100 * score / total)


def _quiz_average(db: Session, user_id: int) -> float | None:
    values: list[float] = []
    quizzes = db.query(QuizAttempt).filter(QuizAttempt.user_id == user_id).all()
    challenges = db.query(DailyChallenge).filter(DailyChallenge.user_id == user_id, DailyChallenge.completed.is_(True)).all()
    for quiz in quizzes:
        if quiz.total:
            values.append(100 * quiz.score / quiz.total)
    for challenge in challenges:
        if challenge.total and challenge.score is not None:
            values.append(100 * challenge.score / challenge.total)
    if not values:
        return None
    return round(sum(values) / len(values), 1)


def _activity_series(db: Session, user_id: int, days: int) -> list[dict]:
    today = utcnow().date()
    start = today - timedelta(days=days - 1)
    rows = (
        db.query(ActivityLog.activity_date, func.count(ActivityLog.id))
        .filter(
            ActivityLog.user_id == user_id,
            ActivityLog.activity_type.in_(LEARNING_TYPES),
            ActivityLog.activity_date >= start,
            ActivityLog.activity_date <= today,
        )
        .group_by(ActivityLog.activity_date)
        .all()
    )
    counts = {as_date(day).isoformat(): int(count) for day, count in rows}
    return [{"date": (start + timedelta(days=offset)).isoformat(), "count": counts.get((start + timedelta(days=offset)).isoformat(), 0)} for offset in range(days)]


def _quiz_trend(db: Session, user_id: int, limit: int = 8) -> list[dict]:
    events: list[tuple] = []
    for quiz in db.query(QuizAttempt).filter(QuizAttempt.user_id == user_id).all():
        events.append(
            (
                quiz.created_at,
                {
                    "label": quiz.category or "Grammar",
                    "kind": "grammar",
                    "score": _percent(quiz.score, quiz.total),
                    "taken_at": quiz.created_at,
                },
            )
        )
    for challenge in db.query(DailyChallenge).filter(DailyChallenge.user_id == user_id, DailyChallenge.completed.is_(True)).all():
        taken = challenge.completed_at or challenge.created_at
        events.append(
            (
                taken,
                {
                    "label": "Daily challenge",
                    "kind": "daily",
                    "score": _percent(challenge.score or 0, challenge.total),
                    "taken_at": taken,
                },
            )
        )
    events.sort(key=lambda item: item[0])
    return [item[1] for item in events[-limit:]]


def learning_streak(db: Session, user_id: int) -> int:
    rows = (
        db.query(ActivityLog.activity_date)
        .filter(ActivityLog.user_id == user_id, ActivityLog.activity_type.in_(LEARNING_TYPES))
        .distinct()
        .all()
    )
    days = {as_date(row[0]) for row in rows}
    today = utcnow().date()
    if today in days:
        cursor = today
    elif today - timedelta(days=1) in days:
        cursor = today - timedelta(days=1)
    else:
        return 0
    streak = 0
    while cursor in days:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def build_dashboard(db: Session, user: User) -> dict:
    today = utcnow().date()
    today_actions = (
        db.query(ActivityLog)
        .filter(
            ActivityLog.user_id == user.id,
            ActivityLog.activity_type.in_(LEARNING_TYPES),
            ActivityLog.activity_date == today,
        )
        .count()
    )
    learned_words = (
        db.query(UserVocabularyProgress)
        .filter(UserVocabularyProgress.user_id == user.id, UserVocabularyProgress.learned.is_(True))
        .count()
    )
    recent = (
        db.query(ActivityLog)
        .filter(ActivityLog.user_id == user.id)
        .order_by(ActivityLog.created_at.desc(), ActivityLog.id.desc())
        .limit(8)
        .all()
    )
    return {
        "display_name": user.display_name,
        "english_level": user.english_level,
        "daily_goal": user.daily_goal,
        "today_actions": today_actions,
        "learned_words": learned_words,
        "quiz_average": _quiz_average(db, user.id),
        "streak": learning_streak(db, user.id),
        "recent_activity": recent,
        "weekly_activity": _activity_series(db, user.id, 7),
        "quiz_trend": _quiz_trend(db, user.id, 8),
    }


def build_progress(db: Session, user: User) -> dict:
    learned_rows = (
        db.query(VocabularyWord.difficulty, func.count(UserVocabularyProgress.id))
        .join(UserVocabularyProgress, UserVocabularyProgress.word_id == VocabularyWord.id)
        .filter(UserVocabularyProgress.user_id == user.id, UserVocabularyProgress.learned.is_(True))
        .group_by(VocabularyWord.difficulty)
        .all()
    )
    learned_map = {level: int(count) for level, count in learned_rows}
    known, unknown = (
        db.query(
            func.coalesce(func.sum(UserVocabularyProgress.known_count), 0),
            func.coalesce(func.sum(UserVocabularyProgress.unknown_count), 0),
        )
        .filter(UserVocabularyProgress.user_id == user.id)
        .one()
    )
    known_count = int(known or 0)
    unknown_count = int(unknown or 0)
    reviews = known_count + unknown_count
    history: list[dict] = []
    for quiz in db.query(QuizAttempt).filter(QuizAttempt.user_id == user.id).all():
        history.append(
            {
                "id": quiz.id,
                "kind": "grammar",
                "label": quiz.category or "Mixed grammar",
                "score": quiz.score,
                "total": quiz.total,
                "percent": _percent(quiz.score, quiz.total),
                "created_at": quiz.created_at,
            }
        )
    for challenge in db.query(DailyChallenge).filter(DailyChallenge.user_id == user.id, DailyChallenge.completed.is_(True)).all():
        history.append(
            {
                "id": challenge.id,
                "kind": "daily",
                "label": "Daily challenge",
                "score": challenge.score or 0,
                "total": challenge.total,
                "percent": _percent(challenge.score or 0, challenge.total),
                "created_at": challenge.completed_at or challenge.created_at,
            }
        )
    for attempt in db.query(ReadingAttempt).filter(ReadingAttempt.user_id == user.id).all():
        history.append(
            {
                "id": attempt.id,
                "kind": "reading",
                "label": attempt.passage.title if attempt.passage else "Reading",
                "score": attempt.score,
                "total": attempt.total,
                "percent": _percent(attempt.score, attempt.total),
                "created_at": attempt.created_at,
            }
        )
    history.sort(key=lambda item: item["created_at"], reverse=True)
    return {
        "learned_words": sum(learned_map.values()),
        "favorite_words": db.query(FavoriteWord).filter(FavoriteWord.user_id == user.id).count(),
        "catalog_size": db.query(VocabularyWord).count(),
        "quiz_average": _quiz_average(db, user.id),
        "streak": learning_streak(db, user.id),
        "flashcards_known": known_count,
        "flashcards_unknown": unknown_count,
        "flashcard_accuracy": round(100 * known_count / reviews, 1) if reviews else None,
        "readings_completed": db.query(ReadingAttempt).filter(ReadingAttempt.user_id == user.id).count(),
        "writings_submitted": db.query(WritingSubmission).filter(WritingSubmission.user_id == user.id).count(),
        "learned_by_level": [{"level": level, "count": learned_map.get(level, 0)} for level in LEVELS],
        "daily_activity": _activity_series(db, user.id, 14),
        "quiz_trend": _quiz_trend(db, user.id, 12),
        "history": history[:30],
    }

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import User, UserVocabularyProgress, VocabularyWord
from app.schemas import FlashcardReviewIn, Level, VocabularyOut, WordStateOut
from app.services.activity import log_activity
from app.services.words import get_or_create_progress, serialize_word, user_word_state, word_state_payload
from app.utils import utcnow

router = APIRouter()


@router.get("", response_model=list[VocabularyOut])
def list_flashcards(
    level: Level | None = None,
    unlearned_only: bool = False,
    limit: int = Query(default=20, ge=1, le=50),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    query = db.query(VocabularyWord)
    if level:
        query = query.filter(VocabularyWord.difficulty == level)
    if unlearned_only:
        learned_ids = [
            row[0]
            for row in db.query(UserVocabularyProgress.word_id)
            .filter(UserVocabularyProgress.user_id == user.id, UserVocabularyProgress.learned.is_(True))
            .all()
        ]
        if learned_ids:
            query = query.filter(~VocabularyWord.id.in_(learned_ids))
    words = query.order_by(VocabularyWord.difficulty.asc(), VocabularyWord.word.asc()).limit(limit).all()
    progress, favorites = user_word_state(db, user.id, [word.id for word in words])
    return [serialize_word(word, progress, favorites) for word in words]


@router.post("/review", response_model=WordStateOut)
def review_card(
    payload: FlashcardReviewIn,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    word = db.get(VocabularyWord, payload.word_id)
    if word is None:
        raise HTTPException(status_code=404, detail="Word not found")
    progress = get_or_create_progress(db, user.id, word.id)
    progress.last_reviewed_at = utcnow()
    progress.updated_at = utcnow()
    if payload.known:
        progress.known_count += 1
        summary = f"Flashcard: you knew '{word.word}'"
    else:
        progress.unknown_count += 1
        summary = f"Flashcard: '{word.word}' needs more practice"
    log_activity(db, user.id, "flashcard", summary)
    db.commit()
    return word_state_payload(db, user.id, word.id)

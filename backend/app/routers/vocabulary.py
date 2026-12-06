from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import FavoriteWord, User, UserVocabularyProgress, VocabularyWord
from app.schemas import DailyWordsOut, LearnedIn, Level, VocabularyOut, VocabularyPage, WordStateOut
from app.services.activity import log_activity
from app.services.daily import pick_daily_words
from app.services.words import get_or_create_progress, serialize_word, user_word_state, word_state_payload
from app.utils import utcnow

router = APIRouter()


def _get_word(db: Session, word_id: int) -> VocabularyWord:
    word = db.get(VocabularyWord, word_id)
    if word is None:
        raise HTTPException(status_code=404, detail="Word not found")
    return word


@router.get("/daily", response_model=DailyWordsOut)
def daily_words(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    today = utcnow().date()
    words = pick_daily_words(db, today)
    if len(words) < 5:
        raise HTTPException(status_code=503, detail="Learning content is not initialized. Run python seed.py.")
    progress, favorites = user_word_state(db, user.id, [word.id for word in words])
    return {"date": today.isoformat(), "words": [serialize_word(word, progress, favorites) for word in words]}


@router.get("", response_model=VocabularyPage)
def list_words(
    search: str | None = Query(default=None, max_length=100),
    level: Level | None = None,
    learned: bool | None = None,
    favorite: bool | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=12, ge=1, le=50),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    query = db.query(VocabularyWord)
    if search and search.strip():
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                VocabularyWord.word.ilike(term),
                VocabularyWord.definition.ilike(term),
                VocabularyWord.french_translation.ilike(term),
                VocabularyWord.example_sentence.ilike(term),
            )
        )
    if level:
        query = query.filter(VocabularyWord.difficulty == level)
    if learned is True:
        query = query.join(
            UserVocabularyProgress,
            (UserVocabularyProgress.word_id == VocabularyWord.id)
            & (UserVocabularyProgress.user_id == user.id)
            & (UserVocabularyProgress.learned.is_(True)),
        )
    elif learned is False:
        query = query.outerjoin(
            UserVocabularyProgress,
            (UserVocabularyProgress.word_id == VocabularyWord.id) & (UserVocabularyProgress.user_id == user.id),
        ).filter(or_(UserVocabularyProgress.id.is_(None), UserVocabularyProgress.learned.is_(False)))
    if favorite is True:
        query = query.join(
            FavoriteWord,
            (FavoriteWord.word_id == VocabularyWord.id) & (FavoriteWord.user_id == user.id),
        )
    total = query.count()
    pages = (total + page_size - 1) // page_size if total else 0
    items = query.order_by(VocabularyWord.word.asc()).offset((page - 1) * page_size).limit(page_size).all()
    progress, favorites = user_word_state(db, user.id, [word.id for word in items])
    return {
        "items": [VocabularyOut.model_validate(serialize_word(word, progress, favorites)) for word in items],
        "total": total,
        "page": page,
        "page_size": page_size,
        "pages": pages,
    }


@router.get("/{word_id}", response_model=VocabularyOut)
def get_word(word_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    word = _get_word(db, word_id)
    progress, favorites = user_word_state(db, user.id, [word.id])
    return serialize_word(word, progress, favorites)


@router.post("/{word_id}/favorite", response_model=WordStateOut)
def toggle_favorite(word_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    word = _get_word(db, word_id)
    existing = db.query(FavoriteWord).filter(FavoriteWord.user_id == user.id, FavoriteWord.word_id == word.id).one_or_none()
    if existing is None:
        db.add(FavoriteWord(user_id=user.id, word_id=word.id))
    else:
        db.delete(existing)
    db.commit()
    return word_state_payload(db, user.id, word.id)


@router.post("/{word_id}/learned", response_model=WordStateOut)
def set_learned(
    word_id: int,
    payload: LearnedIn,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    word = _get_word(db, word_id)
    progress = get_or_create_progress(db, user.id, word.id)
    was_learned = progress.learned
    progress.learned = payload.learned
    progress.updated_at = utcnow()
    if payload.learned and not was_learned:
        progress.learned_at = utcnow()
        log_activity(db, user.id, "word_learned", f"Marked '{word.word}' as learned")
    if not payload.learned:
        progress.learned_at = None
    db.commit()
    return word_state_payload(db, user.id, word.id)

from __future__ import annotations

from sqlalchemy.orm import Session

from app.models import FavoriteWord, UserVocabularyProgress, VocabularyWord


def user_word_state(db: Session, user_id: int, word_ids: list[int]) -> tuple[dict[int, UserVocabularyProgress], set[int]]:
    if not word_ids:
        return {}, set()
    progress_rows = (
        db.query(UserVocabularyProgress)
        .filter(UserVocabularyProgress.user_id == user_id, UserVocabularyProgress.word_id.in_(word_ids))
        .all()
    )
    favorite_rows = db.query(FavoriteWord.word_id).filter(FavoriteWord.user_id == user_id, FavoriteWord.word_id.in_(word_ids)).all()
    return {row.word_id: row for row in progress_rows}, {row[0] for row in favorite_rows}


def serialize_word(
    word: VocabularyWord,
    progress: dict[int, UserVocabularyProgress],
    favorites: set[int],
) -> dict:
    row = progress.get(word.id)
    return {
        "id": word.id,
        "word": word.word,
        "part_of_speech": word.part_of_speech,
        "definition": word.definition,
        "french_translation": word.french_translation,
        "example_sentence": word.example_sentence,
        "pronunciation": word.pronunciation,
        "difficulty": word.difficulty,
        "is_learned": bool(row and row.learned),
        "is_favorite": word.id in favorites,
        "known_count": row.known_count if row else 0,
        "unknown_count": row.unknown_count if row else 0,
    }


def get_or_create_progress(db: Session, user_id: int, word_id: int) -> UserVocabularyProgress:
    row = (
        db.query(UserVocabularyProgress)
        .filter(UserVocabularyProgress.user_id == user_id, UserVocabularyProgress.word_id == word_id)
        .one_or_none()
    )
    if row is not None:
        return row
    row = UserVocabularyProgress(user_id=user_id, word_id=word_id, learned=False, known_count=0, unknown_count=0)
    db.add(row)
    db.flush()
    return row


def word_state_payload(db: Session, user_id: int, word_id: int) -> dict:
    progress, favorites = user_word_state(db, user_id, [word_id])
    row = progress.get(word_id)
    return {
        "word_id": word_id,
        "is_learned": bool(row and row.learned),
        "is_favorite": word_id in favorites,
        "known_count": row.known_count if row else 0,
        "unknown_count": row.unknown_count if row else 0,
    }

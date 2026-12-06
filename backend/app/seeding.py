"""Insert the built-in learning catalog without duplicating existing rows."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.config import get_settings
from app.data import WORDS
from app.data.grammar import LESSONS, QUESTIONS
from app.data.reading import PASSAGES
from app import database
from app.models import Base, GrammarLesson, GrammarQuestion, ReadingPassage, VocabularyWord


def seed_database(db: Session) -> dict[str, int]:
    added = {"words": 0, "lessons": 0, "questions": 0, "passages": 0}
    seen_words: set[str] = set()

    for word, part, level, pronunciation, french, definition, example in WORDS:
        key = word.strip().lower()
        if key in seen_words:
            continue
        seen_words.add(key)
        if db.query(VocabularyWord.id).filter(VocabularyWord.word == key).first():
            continue
        db.add(
            VocabularyWord(
                word=key,
                part_of_speech=part,
                definition=definition,
                french_translation=french,
                example_sentence=example,
                pronunciation=pronunciation,
                difficulty=level,
            )
        )
        added["words"] += 1

    lesson_ids: dict[str, int] = {}
    for item in LESSONS:
        existing = db.query(GrammarLesson).filter(GrammarLesson.title == item["title"]).one_or_none()
        if existing is None:
            existing = GrammarLesson(
                title=item["title"],
                category=item["category"],
                level=item["level"],
                sort_order=item["sort_order"],
                summary=item["summary"],
                content=item["content"],
                examples=item["examples"],
            )
            db.add(existing)
            db.flush()
            added["lessons"] += 1
        lesson_ids[existing.title] = existing.id

    for item in QUESTIONS:
        if db.query(GrammarQuestion.id).filter(GrammarQuestion.prompt == item["prompt"]).first():
            continue
        db.add(
            GrammarQuestion(
                lesson_id=lesson_ids.get(item["lesson_title"]),
                category=item["category"],
                level=item["level"],
                prompt=item["prompt"],
                options=item["options"],
                correct_index=item["correct_index"],
                explanation=item["explanation"],
            )
        )
        added["questions"] += 1

    for item in PASSAGES:
        if db.query(ReadingPassage.id).filter(ReadingPassage.title == item["title"]).first():
            continue
        db.add(
            ReadingPassage(
                title=item["title"],
                level=item["level"],
                content=item["content"],
                questions=item["questions"],
            )
        )
        added["passages"] += 1

    db.commit()
    return added


def main() -> None:
    settings = get_settings()

    database.init_engine(settings.resolved_database_url)

    Base.metadata.create_all(bind=database.get_engine())

    db = database.SessionLocal()

    try:
        stats = seed_database(db)

        totals = {
            "words": db.query(VocabularyWord).count(),
            "lessons": db.query(GrammarLesson).count(),
            "questions": db.query(GrammarQuestion).count(),
            "passages": db.query(ReadingPassage).count(),
        }

        print(f"Inserted this run: {stats}")
        print(f"Catalog totals: {totals}")

    finally:
        db.close()
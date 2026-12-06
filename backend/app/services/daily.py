from __future__ import annotations

import random
from datetime import date

from sqlalchemy.orm import Session

from app.models import GrammarQuestion, VocabularyWord


def pick_daily_words(db: Session, day: date) -> list[VocabularyWord]:
    words = db.query(VocabularyWord).order_by(VocabularyWord.id.asc()).all()
    if len(words) < 5:
        return []
    picker = random.Random(day.toordinal())
    return picker.sample(words, 5)


def build_daily_questions(db: Session, day: date) -> list[dict]:
    grammar_rows = db.query(GrammarQuestion).order_by(GrammarQuestion.id.asc()).all()
    words = db.query(VocabularyWord).order_by(VocabularyWord.id.asc()).all()
    if len(grammar_rows) < 5 or len(words) < 8:
        raise ValueError("Learning content is not initialized")

    picker = random.Random(day.toordinal() + 17)
    chosen_grammar = picker.sample(grammar_rows, 5)
    chosen_words = picker.sample(words, 5)
    questions: list[dict] = []

    for item in chosen_grammar:
        questions.append(
            {
                "id": f"g-{item.id}",
                "kind": "grammar",
                "category": item.category,
                "prompt": item.prompt,
                "options": list(item.options),
                "correct_index": item.correct_index,
                "explanation": item.explanation,
            }
        )

    for word in chosen_words:
        distractors = [other for other in words if other.id != word.id and other.definition != word.definition]
        picked = picker.sample(distractors, 3)
        options = [word.definition, picked[0].definition, picked[1].definition, picked[2].definition]
        picker.shuffle(options)
        questions.append(
            {
                "id": f"v-{word.id}",
                "kind": "vocabulary",
                "category": "vocabulary",
                "prompt": f'What is the meaning of "{word.word}"?',
                "options": options,
                "correct_index": options.index(word.definition),
                "explanation": f'"{word.word}" means: {word.definition} Example: {word.example_sentence}',
            }
        )

    picker.shuffle(questions)
    return questions


def reveal_daily_questions(questions: list[dict], answers: list[dict] | None, reveal: bool) -> list[dict]:
    selected = {item["id"]: item["selected_index"] for item in (answers or [])}
    public: list[dict] = []
    for question in questions:
        payload = {
            "id": question["id"],
            "kind": question["kind"],
            "category": question["category"],
            "prompt": question["prompt"],
            "options": question["options"],
            "correct_index": None,
            "explanation": None,
            "selected_index": None,
            "correct": None,
        }
        if reveal:
            choice = selected.get(question["id"])
            payload["correct_index"] = question["correct_index"]
            payload["explanation"] = question["explanation"]
            payload["selected_index"] = choice
            payload["correct"] = choice == question["correct_index"]
        public.append(payload)
    return public

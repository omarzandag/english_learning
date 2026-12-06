from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

Level = Literal["A1", "A2", "B1", "B2", "C1", "C2"]


def validate_password(value: str) -> str:
    if len(value) < 8:
        raise ValueError("Password must be at least 8 characters")
    if len(value.encode("utf-8")) > 72:
        raise ValueError("Password must be at most 72 bytes")
    if not any(character.isalpha() for character in value) or not any(character.isdigit() for character in value):
        raise ValueError("Password must include at least one letter and one number")
    return value


class APIModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class UserOut(APIModel):
    id: int
    email: str
    display_name: str
    english_level: str
    daily_goal: int
    created_at: datetime


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class RegisterIn(BaseModel):
    email: EmailStr
    password: str
    display_name: str = Field(min_length=2, max_length=80)
    english_level: Level = "A1"
    daily_goal: int = Field(default=10, ge=1, le=50)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.strip().lower()

    @field_validator("display_name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Display name must be at least 2 characters")
        return cleaned

    @field_validator("password")
    @classmethod
    def check_password(cls, value: str) -> str:
        return validate_password(value)


class LoginIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.strip().lower()


class UserUpdate(BaseModel):
    display_name: str = Field(min_length=2, max_length=80)
    english_level: Level
    daily_goal: int = Field(ge=1, le=50)

    @field_validator("display_name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Display name must be at least 2 characters")
        return cleaned


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=72)
    new_password: str

    @field_validator("new_password")
    @classmethod
    def check_password(cls, value: str) -> str:
        return validate_password(value)


class MessageOut(BaseModel):
    message: str


class VocabularyOut(APIModel):
    id: int
    word: str
    part_of_speech: str
    definition: str
    french_translation: str
    example_sentence: str
    pronunciation: str
    difficulty: str
    is_learned: bool
    is_favorite: bool
    known_count: int
    unknown_count: int


class VocabularyPage(BaseModel):
    items: list[VocabularyOut]
    total: int
    page: int
    page_size: int
    pages: int


class LearnedIn(BaseModel):
    learned: bool


class WordStateOut(BaseModel):
    word_id: int
    is_learned: bool
    is_favorite: bool
    known_count: int
    unknown_count: int


class DailyWordsOut(BaseModel):
    date: str
    words: list[VocabularyOut]


class FlashcardReviewIn(BaseModel):
    word_id: int
    known: bool


class ExampleOut(BaseModel):
    sentence: str
    note: str


class LessonOut(APIModel):
    id: int
    title: str
    category: str
    level: str
    sort_order: int
    summary: str
    content: str
    examples: list[ExampleOut]


class GrammarQuestionOut(BaseModel):
    id: int
    category: str
    level: str
    prompt: str
    options: list[str]


class AnswerIn(BaseModel):
    question_id: int
    selected_index: int = Field(ge=0, le=10)


class CheckOut(BaseModel):
    question_id: int
    correct: bool
    correct_index: int
    explanation: str


class AttemptIn(BaseModel):
    answers: list[AnswerIn] = Field(min_length=1, max_length=30)


class AttemptResultOut(BaseModel):
    id: int
    score: int
    total: int
    percent: int
    category: str
    results: list[dict]


class AttemptHistoryOut(APIModel):
    id: int
    quiz_type: str
    category: str | None
    score: int
    total: int
    percent: int
    created_at: datetime


class DailyAnswerIn(BaseModel):
    id: str = Field(min_length=1, max_length=40)
    selected_index: int = Field(ge=0, le=10)


class DailySubmitIn(BaseModel):
    answers: list[DailyAnswerIn] = Field(min_length=1, max_length=20)


class DailyQuestionOut(BaseModel):
    id: str
    kind: str
    category: str
    prompt: str
    options: list[str]
    correct_index: int | None = None
    explanation: str | None = None
    selected_index: int | None = None
    correct: bool | None = None


class DailyChallengeOut(BaseModel):
    date: str
    completed: bool
    score: int | None
    total: int
    percent: int | None
    questions: list[DailyQuestionOut]


class ReadingQuestionPublic(BaseModel):
    id: int
    question: str
    options: list[str]


class PassageSummary(BaseModel):
    id: int
    title: str
    level: str
    excerpt: str
    word_count: int
    question_count: int
    best_score: int | None
    best_total: int | None
    attempts: int


class ReadingDetail(BaseModel):
    id: int
    title: str
    level: str
    content: str
    questions: list[ReadingQuestionPublic]
    best_score: int | None
    best_total: int | None
    attempts: int


class ReadingAnswerIn(BaseModel):
    id: int
    selected_index: int = Field(ge=0, le=10)


class ReadingSubmitIn(BaseModel):
    answers: list[ReadingAnswerIn] = Field(min_length=1, max_length=12)


class ReadingResultOut(BaseModel):
    score: int
    total: int
    percent: int
    results: list[dict]


class WritingIn(BaseModel):
    title: str = Field(default="Untitled", max_length=120)
    content: str = Field(min_length=1, max_length=8000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        cleaned = value.strip()
        return cleaned or "Untitled"

    @field_validator("content")
    @classmethod
    def clean_content(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Write something before submitting")
        return cleaned


class WritingOut(APIModel):
    id: int
    title: str
    content: str
    word_count: int
    sentence_count: int
    feedback: str
    created_at: datetime


class ActivityOut(APIModel):
    id: int
    activity_type: str
    summary: str
    created_at: datetime


class DayCount(BaseModel):
    date: str
    count: int


class QuizPoint(BaseModel):
    label: str
    kind: str
    score: int
    taken_at: datetime


class LevelCount(BaseModel):
    level: str
    count: int


class DashboardOut(BaseModel):
    display_name: str
    english_level: str
    daily_goal: int
    today_actions: int
    learned_words: int
    quiz_average: float | None
    streak: int
    recent_activity: list[ActivityOut]
    weekly_activity: list[DayCount]
    quiz_trend: list[QuizPoint]


class ScoreHistoryItem(BaseModel):
    id: int
    kind: str
    label: str
    score: int
    total: int
    percent: int
    created_at: datetime


class ProgressOut(BaseModel):
    learned_words: int
    favorite_words: int
    catalog_size: int
    quiz_average: float | None
    streak: int
    flashcards_known: int
    flashcards_unknown: int
    flashcard_accuracy: float | None
    readings_completed: int
    writings_submitted: int
    learned_by_level: list[LevelCount]
    daily_activity: list[DayCount]
    quiz_trend: list[QuizPoint]
    history: list[ScoreHistoryItem]

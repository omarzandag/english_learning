from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import User, WritingSubmission
from app.schemas import WritingIn, WritingOut
from app.services.activity import log_activity
from app.services.writing_feedback import analyze_writing

router = APIRouter()


@router.get("", response_model=list[WritingOut])
def list_writings(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[WritingSubmission]:
    return (
        db.query(WritingSubmission)
        .filter(WritingSubmission.user_id == user.id)
        .order_by(WritingSubmission.created_at.desc(), WritingSubmission.id.desc())
        .limit(50)
        .all()
    )


@router.post("", response_model=WritingOut, status_code=201)
def create_writing(payload: WritingIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> WritingSubmission:
    analysis = analyze_writing(payload.content)
    submission = WritingSubmission(
        user_id=user.id,
        title=payload.title,
        content=payload.content,
        word_count=int(analysis["word_count"]),
        sentence_count=int(analysis["sentence_count"]),
        feedback=str(analysis["feedback"]),
    )
    db.add(submission)
    log_activity(db, user.id, "writing", f"Writing practice: {submission.title} ({submission.word_count} words)")
    db.commit()
    db.refresh(submission)
    return submission


@router.get("/{writing_id}", response_model=WritingOut)
def get_writing(writing_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> WritingSubmission:
    submission = db.get(WritingSubmission, writing_id)
    if submission is None or submission.user_id != user.id:
        raise HTTPException(status_code=404, detail="Writing not found")
    return submission

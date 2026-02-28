from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.score import ScoreCreate, ScoreOut
from app import models

router = APIRouter()


# -----------------------------
# Create score by student_name
# -----------------------------
@router.post("/", response_model=ScoreOut)
def create_score(score: ScoreCreate, db: Session = Depends(get_db)):
    # Step 1: Get the student by full_name
    student = db.query(models.Student).filter(
        models.Student.full_name == score.student_name
    ).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Step 2: Create score
    db_score = models.Score(
        student_id=student.id,
        term=score.term,
        ca1=score.ca1,
        ca2=score.ca2,
        exam=score.exam,
    )
    db.add(db_score)
    db.commit()
    db.refresh(db_score)

    return db_score


# -----------------------------
# Get all scores by student_name
# -----------------------------
@router.get("/{student_name}", response_model=list[ScoreOut])
def get_scores(student_name: str, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(
        models.Student.full_name == student_name
    ).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    scores = db.query(models.Score).filter(
        models.Score.student_id == student.id
    ).all()

    return scores
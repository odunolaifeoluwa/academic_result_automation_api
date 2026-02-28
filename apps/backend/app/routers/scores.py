from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.score import ScoreCreate, ScoreOut, ScoreCreateByName
from app.services import score_service
from app import models

router = APIRouter()


@router.post("/", response_model=ScoreOut)
def create_score(score: ScoreCreate, db: Session = Depends(get_db)):
    return score_service.create_score(db, score)


@router.post("/by-name", response_model=ScoreOut)
def create_score_by_name(score: ScoreCreateByName, db: Session = Depends(get_db)):
    return score_service.create_score_by_name(db, score)


@router.get("/{score_id}", response_model=ScoreOut)
def get_score(score_id: int, db: Session = Depends(get_db)):
    score = db.query(models.Score).filter(models.Score.id == score_id).first()

    if not score:
        raise HTTPException(status_code=404, detail="Score not found")

    return score
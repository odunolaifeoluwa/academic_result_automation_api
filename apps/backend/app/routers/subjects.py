from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models
from app.schemas.subject import SubjectCreate, SubjectOut

router = APIRouter()


@router.post("/", response_model=SubjectOut)
def create_subject(subject: SubjectCreate, db: Session = Depends(get_db)):

    existing = db.query(models.Subject).filter(
        models.Subject.name == subject.name
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Subject already exists")

    db_subject = models.Subject(name=subject.name)

    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)

    return db_subject


@router.get("/", response_model=list[SubjectOut])
def get_subjects(db: Session = Depends(get_db)):
    return db.query(models.Subject).all()
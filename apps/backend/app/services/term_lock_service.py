from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models


def lock_term(db: Session, class_name: str, term: str):

    existing = db.query(models.TermLock).filter(
        models.TermLock.class_name == class_name,
        models.TermLock.term == term
    ).first()

    if existing:
        existing.is_locked = True
    else:
        new_lock = models.TermLock(
            class_name=class_name,
            term=term,
            is_locked=True
        )
        db.add(new_lock)

    db.commit()

    return {"message": f"{class_name} {term} is now locked"}


def unlock_term(db: Session, class_name: str, term: str):

    existing = db.query(models.TermLock).filter(
        models.TermLock.class_name == class_name,
        models.TermLock.term == term
    ).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Term lock not found")

    existing.is_locked = False
    db.commit()

    return {"message": f"{class_name} {term} is now unlocked"}


def check_if_locked(db: Session, class_name: str, term: str):

    existing = db.query(models.TermLock).filter(
        models.TermLock.class_name == class_name,
        models.TermLock.term == term,
        models.TermLock.is_locked == True
    ).first()

    if existing:
        raise HTTPException(
            status_code=403,
            detail="This term is locked. No changes allowed."
        )
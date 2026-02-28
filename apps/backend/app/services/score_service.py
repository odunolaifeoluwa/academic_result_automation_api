from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models
from app.schemas.score import ScoreCreate, ScoreCreateByName
from app.services import term_lock_service


# ==============================
# CREATE SCORE BY ID
# ==============================
def create_score(db: Session, score_data: ScoreCreate):

    # 1️⃣ Get student
    student = db.query(models.Student).filter(
        models.Student.id == score_data.student_id
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # 2️⃣ Get subject
    subject = db.query(models.Subject).filter(
        models.Subject.id == score_data.subject_id
    ).first()

    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")

    # 🔒 Check if term is locked
    term_lock = db.query(models.TermLock).filter(
        models.TermLock.class_name == student.class_.name,
        models.TermLock.term == score_data.term,
        models.TermLock.is_locked == True
    ).first()

    if term_lock:
        raise HTTPException(
            status_code=403,
            detail="This term is locked. No changes allowed."
        )

    # 🔒 Duplicate protection
    existing_score = db.query(models.Score).filter(
        models.Score.student_id == student.id,
        models.Score.subject_id == subject.id,
        models.Score.term == score_data.term
    ).first()

    if existing_score:
        raise HTTPException(
            status_code=400,
            detail="Score already exists for this student, subject, and term"
        )

    # 3️⃣ Calculate total
    total = score_data.ca1 + score_data.ca2 + score_data.exam

    # 4️⃣ Create score
    new_score = models.Score(
        student_id=student.id,
        subject_id=subject.id,
        term=score_data.term,
        ca1=score_data.ca1,
        ca2=score_data.ca2,
        exam=score_data.exam,
        total=total
    )

    db.add(new_score)
    db.commit()
    db.refresh(new_score)

    return new_score


# ==============================
# CREATE SCORE BY NAME
# ==============================
def create_score_by_name(db: Session, score_data: ScoreCreateByName):

    # 1️⃣ Find class
    db_class = db.query(models.Class).filter(
        models.Class.name == score_data.class_name
    ).first()

    if not db_class:
        raise HTTPException(status_code=404, detail="Class not found")

    # 🔒 Check if term is locked
    term_lock_service.check_if_locked(
        db,
        score_data.class_name,
        score_data.term
    )

    # 2️⃣ Find student
    db_student = db.query(models.Student).filter(
        models.Student.full_name == score_data.student_name,
        models.Student.class_id == db_class.id
    ).first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    # 3️⃣ Find subject
    db_subject = db.query(models.Subject).filter(
        models.Subject.name == score_data.subject_name
    ).first()

    if not db_subject:
        raise HTTPException(status_code=404, detail="Subject not found")

    # 🔒 Duplicate protection
    existing_score = db.query(models.Score).filter(
        models.Score.student_id == db_student.id,
        models.Score.subject_id == db_subject.id,
        models.Score.term == score_data.term
    ).first()

    if existing_score:
        raise HTTPException(
            status_code=400,
            detail="Score already exists for this student, subject, and term"
        )

    # 4️⃣ Calculate total
    total = score_data.ca1 + score_data.ca2 + score_data.exam

    # 5️⃣ Create score
    new_score = models.Score(
        student_id=db_student.id,
        subject_id=db_subject.id,
        term=score_data.term,
        ca1=score_data.ca1,
        ca2=score_data.ca2,
        exam=score_data.exam,
        total=total
    )

    db.add(new_score)
    db.commit()
    db.refresh(new_score)

    return new_score
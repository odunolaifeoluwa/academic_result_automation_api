from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models


def calculate_student_term_result(
    db: Session,
    class_name: str,
    student_name: str,
    term: str
):

    # 1️⃣ Find class
    db_class = db.query(models.Class).filter(
        models.Class.name == class_name
    ).first()

    if not db_class:
        raise HTTPException(status_code=404, detail="Class not found")

    # 2️⃣ Find student inside that class
    student = db.query(models.Student).filter(
        models.Student.full_name == student_name,
        models.Student.class_id == db_class.id
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found in this class")

    # 3️⃣ Get scores for that term
    scores = db.query(models.Score).filter(
        models.Score.student_id == student.id,
        models.Score.term == term
    ).all()

    if not scores:
        raise HTTPException(status_code=404, detail="No scores found for this term")

    total_score = sum(score.total for score in scores)
    number_of_subjects = len(scores)
    average = total_score / number_of_subjects

    # 4️⃣ Get all students in same class for same term
    class_students = db.query(models.Score).join(models.Student).filter(
        models.Student.class_id == db_class.id,
        models.Score.term == term
    ).all()

    # 5️⃣ Calculate totals per student
    student_totals = {}

    for score in class_students:
        student_totals.setdefault(score.student_id, 0)
        student_totals[score.student_id] += score.total

    # 6️⃣ Sort descending
    sorted_totals = sorted(student_totals.items(), key=lambda x: x[1], reverse=True)

    # 7️⃣ Determine position
    position = [
        i + 1
        for i, (sid, _) in enumerate(sorted_totals)
        if sid == student.id
    ][0]

    return {
        "class": class_name,
        "student_name": student.full_name,
        "term": term,
        "total_score": total_score,
        "average": round(average, 2),
        "position_in_class": position,
        "number_of_subjects": number_of_subjects
    }
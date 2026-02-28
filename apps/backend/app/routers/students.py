from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models
from app.schemas.student import StudentCreate, StudentOut
from app.core.dependencies import require_admin

router = APIRouter()


# -----------------------------
# Create student
# -----------------------------
@router.post("/", response_model=StudentOut)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_admin)
):
    # ✅ Step 1: Check if class exists
    existing_class = db.query(models.Class).filter(
        models.Class.id == student.class_id
    ).first()

    if not existing_class:
        raise HTTPException(
            status_code=400,
            detail="Class does not exist"
        )

    # ✅ Step 2: Check if student already exists
    existing_student = db.query(models.Student).filter(
        models.Student.full_name == student.full_name
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Student with this name already exists"
        )

    # ✅ Step 3: Create student
    db_student = models.Student(
        full_name=student.full_name,
        class_id=student.class_id
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# -----------------------------
# Get student by full_name
# -----------------------------
@router.get("/{full_name}", response_model=StudentOut)
def get_student_by_name(
    full_name: str,
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(
        models.Student.full_name == full_name
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student
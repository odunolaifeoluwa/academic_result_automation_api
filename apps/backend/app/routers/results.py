from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.result_services import calculate_student_term_result

router = APIRouter(prefix="/results", tags=["Results"])


@router.get("/{class_name}/{student_name}/{term}")
def student_term_result(
    class_name: str,
    student_name: str,
    term: str,
    db: Session = Depends(get_db)
):
    return calculate_student_term_result(db, class_name, student_name, term)
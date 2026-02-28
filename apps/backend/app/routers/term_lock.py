from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import term_lock_service
from app.dependencies.role_checker import require_admin

router = APIRouter(prefix="/term-lock", tags=["Term Lock"])


@router.post("/lock/{class_name}/{term}")
def lock_term(
    class_name: str,
    term: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_admin)  # 🔐 Admin only
):
    return term_lock_service.lock_term(db, class_name, term)


@router.post("/unlock/{class_name}/{term}")
def unlock_term(
    class_name: str,
    term: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_admin)  # 🔐 Admin only
):
    return term_lock_service.unlock_term(db, class_name, term)
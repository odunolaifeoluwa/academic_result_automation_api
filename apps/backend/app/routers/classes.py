from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from app.schemas.class_schema import ClassCreate, ClassOut

router = APIRouter()


@router.post("/", response_model=ClassOut)
def create_class(
    class_data: ClassCreate,
    db: Session = Depends(get_db),
):
    new_class = models.Class(
        class_name=class_data.class_name
    )

    db.add(new_class)
    db.commit()
    db.refresh(new_class)

    return new_class
from typing import Annotated
from pydantic import BaseModel, Field, ConfigDict

# -----------------------------
# Base schema for score input
# -----------------------------
class ScoreBase(BaseModel):
    term: str
    ca1: Annotated[int, Field(ge=0, le=15)]
    ca2: Annotated[int, Field(ge=0, le=15)]
    exam: Annotated[int, Field(ge=0, le=70)]

# -----------------------------
# Schema for creating a score by student name
# -----------------------------
class ScoreCreate(ScoreBase):
    student_name: str  # <-- replaces student_id
    subject_name: str  # optional, keep if you need subject info
    class_name: str    # optional, if needed

# -----------------------------
# Schema for returning score
# -----------------------------
class ScoreOut(ScoreBase):
    id: int
    total: int  # sum of ca1 + ca2 + exam

    model_config = ConfigDict(from_attributes=True)
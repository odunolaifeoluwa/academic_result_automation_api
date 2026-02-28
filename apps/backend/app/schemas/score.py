from typing import Annotated
from pydantic import BaseModel, Field, ConfigDict




class ScoreBase(BaseModel):
    student_id: int
    subject_id: int
    term: str
    ca1: Annotated[int, Field(ge=0, le=15)]
    ca2: Annotated[int, Field(ge=0, le=15)]
    exam: Annotated[int, Field(ge=0, le=70)]


class ScoreCreate(ScoreBase):
    pass


class ScoreCreateByName(BaseModel):
    student_name: str
    class_name: str
    subject_name: str
    term: str
    ca1: Annotated[int, Field(ge=0, le=15)]
    ca2: Annotated[int, Field(ge=0, le=15)]
    exam: Annotated[int, Field(ge=0, le=70)]


class ScoreOut(ScoreBase):
    id: int
    total: int

    model_config = ConfigDict(from_attributes=True)
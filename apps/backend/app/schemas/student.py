from pydantic import BaseModel, ConfigDict


class StudentBase(BaseModel):
    full_name: str
    class_id: int


class StudentCreate(StudentBase):
    pass


class StudentOut(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
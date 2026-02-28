from pydantic import BaseModel, ConfigDict


class ClassBase(BaseModel):
    class_name: str


class ClassCreate(ClassBase):
    pass


class ClassOut(ClassBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
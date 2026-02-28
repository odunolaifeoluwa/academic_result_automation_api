from pydantic import BaseModel, ConfigDict

# -----------------------------
# Base schema for student input
# -----------------------------
class StudentBase(BaseModel):
    full_name: str
    class_name: str  

# -----------------------------
# Schema for creating a student
# -----------------------------
class StudentCreate(StudentBase):
    pass

# -----------------------------
# Schema for returning student info
# -----------------------------
class StudentOut(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
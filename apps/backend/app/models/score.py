from sqlalchemy import Integer, String, ForeignKey,  UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.hybrid import hybrid_property

from app.database import Base



class Score(Base):
    __tablename__ = "scores"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"))
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id"))
    term: Mapped[str] = mapped_column(String(20))
    ca1: Mapped[int] = mapped_column(Integer)
    ca2: Mapped[int] = mapped_column(Integer)
    exam: Mapped[int] = mapped_column(Integer)

    student = relationship("Student", back_populates="scores")
    subject = relationship("Subject", back_populates="scores")

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "subject_id",
            "term",
            name="unique_student_subject_term"
        ),
    )

    @hybrid_property
    def total(self):
        return self.ca1 + self.ca2 + self.exam
    
      
    
    
    

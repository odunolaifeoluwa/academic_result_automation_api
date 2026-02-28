from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


class TermLock(Base):
    __tablename__ = "term_locks"

    id = Column(Integer, primary_key=True, index=True)
    class_name = Column(String, nullable=False)
    term = Column(String, nullable=False)
    is_locked = Column(Boolean, default=False)
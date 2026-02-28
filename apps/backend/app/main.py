from fastapi import FastAPI
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager

from app.database import SessionLocal
from app.models import User
from app.core.security import hash_password
from app.config import settings
from app.routers import students, scores, auth, classes, results,subjects,term_lock


def create_first_admin():
    db: Session = SessionLocal()
    admin = db.query(User).filter(User.role == "ADMIN").first()

    if not admin:
        new_admin = User(
            username="admin",
            hashed_password=hash_password(settings.FIRST_ADMIN_PASSWORD),
            role="ADMIN",
        )
        db.add(new_admin)
        db.commit()

    db.close()

# ---- Lifespan ----
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_first_admin()
    yield

# ---- Create App ----
app = FastAPI(title="Academic Result Automation API", description="school result system", version="1.0.0", lifespan=lifespan)


app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(scores.router, prefix="/scores", tags=["Scores"])
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(classes.router,prefix="/classes",
tags=["Classes"])
app.include_router(results.router, prefix="/results", tags=["Results"])
app.include_router(subjects.router, prefix="/subjects", tags=["Subjects"])
app.include_router(term_lock.router, prefix="/term-lock", tags=["Term Lock"])




from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Study Planner API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Study Planner API Running"}


@app.get("/subjects")
def get_subjects(db: Session = Depends(get_db)):
    return db.query(models.Subject).all()


@app.post("/subjects")
def create_subject(subject: schemas.SubjectCreate,
                   db: Session = Depends(get_db)):
    db_subject = models.Subject(
        name=subject.name,
        description=subject.description
    )

    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)

    return db_subject


@app.get("/sessions")
def get_sessions(db: Session = Depends(get_db)):
    return db.query(models.StudySession).all()


@app.post("/sessions")
def create_session(session: schemas.StudySessionCreate,
                   db: Session = Depends(get_db)):

    db_session = models.StudySession(
        duration=session.duration,
        notes=session.notes,
        subject_id=session.subject_id
    )

    db.add(db_session)
    db.commit()
    db.refresh(db_session)

    return db_session
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Study Planner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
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

@app.get("/sessions/{session_id}")
def get_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    session = db.query(models.StudySession).filter(
        models.StudySession.id == session_id
    ).first()

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return session

@app.post("/sessions")
def create_session(
    session: schemas.StudySessionCreate,
    db: Session = Depends(get_db)
):

    db_session = models.StudySession(
        duration=session.duration,
        notes=session.notes,
        subject_id=session.subject_id
    )

    db.add(db_session)
    db.commit()
    db.refresh(db_session)

    return db_session

@app.put("/sessions/{session_id}")
def update_session(
    session_id: int,
    updated_session: schemas.StudySessionCreate,
    db: Session = Depends(get_db)
):
    session = db.query(models.StudySession).filter(
        models.StudySession.id == session_id
    ).first()

    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")

    session.duration = updated_session.duration
    session.notes = updated_session.notes
    session.subject_id = updated_session.subject_id

    db.commit()
    db.refresh(session)

    return session
@app.delete("/sessions/{session_id}")
def delete_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    session = db.query(models.StudySession).filter(
        models.StudySession.id == session_id
    ).first()

    if session:
        db.delete(session)
        db.commit()

    return {"message": "Session deleted"}

from pydantic import BaseModel

class AIRequest(BaseModel):
    message: str

@app.post("/ai/chat")
def ai_chat(request: AIRequest):
    return {
        "response": f"You said: {request.message}"
    }

@app.post("/ai/recommend")
def ai_recommend(request: AIRequest, db: Session = Depends(get_db)):
    subjects = db.query(models.Subject).all()
    subject_names = [s.name for s in subjects]

    return {
        "response": "Here are study recommendations based on your subjects.",
        "message": request.message,
        "subjects": subject_names
    }
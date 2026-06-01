from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)

    study_sessions = relationship(
        "StudySession",
        back_populates="subject"
    )


class StudySession(Base):
    __tablename__ = "study_sessions"

    id = Column(Integer, primary_key=True, index=True)
    duration = Column(Integer)
    notes = Column(String)

    subject_id = Column(
        Integer,
        ForeignKey("subjects.id")
    )

    subject = relationship(
        "Subject",
        back_populates="study_sessions"
    )
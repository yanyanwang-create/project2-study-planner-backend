from pydantic import BaseModel


class SubjectBase(BaseModel):
    name: str
    description: str


class SubjectCreate(SubjectBase):
    pass


class Subject(SubjectBase):
    id: int

    class Config:
        from_attributes = True


class StudySessionBase(BaseModel):
    duration: int
    notes: str
    subject_id: int


class StudySessionCreate(StudySessionBase):
    pass


class StudySession(StudySessionBase):
    id: int

    class Config:
        from_attributes = True
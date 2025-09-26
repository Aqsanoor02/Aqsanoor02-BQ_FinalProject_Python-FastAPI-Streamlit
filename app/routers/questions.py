from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import crud, schemas, database

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/questions")
def read_questions(topic: str = None, limit: int = 5, db: Session = Depends(get_db)):
    return crud.get_questions(db, topic, limit)

@router.post("/questions", response_model=schemas.QuestionOut)
def add_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    return crud.create_question(db, question)

# @router.get("/quiz")
# def get_quiz(topic: str, limit: int = 10, db: Session = Depends(get_db)):
#     return crud.get_questions(db, topic, limit)

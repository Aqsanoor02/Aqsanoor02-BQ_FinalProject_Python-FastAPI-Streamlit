from sqlalchemy.orm import Session
from app import models, schemas
from sqlalchemy.sql import func  

def get_questions(db: Session, topic: str = None, limit: int = 5):
    query = db.query(models.Question)
    if topic:
        query = query.filter(models.Question.topic == topic)

    query = query.order_by(func.random())  
    raw_questions = query.limit(limit).all()

    formatted = []
    for q in raw_questions:
        options = [
            f"A) {q.option_a}",
            f"B) {q.option_b}",
            f"C) {q.option_c}",
            f"D) {q.option_d}"
        ]
        formatted.append({
            "question": q.question,
            "options": options,
            "answer": q.answer
        })
    return formatted

def create_question(db: Session, question: schemas.QuestionCreate):
    db_q = models.Question(**question.dict())
    db.add(db_q)
    db.commit()
    db.refresh(db_q)
    return db_q

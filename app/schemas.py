from pydantic import BaseModel
class QuestionCreate(BaseModel):
    topic: str
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    answer: str

class QuestionOut(QuestionCreate):
    id: int
    class Config:
        orm_mode = True
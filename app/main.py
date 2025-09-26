from fastapi import FastAPI
from app.routers import questions
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(questions.router)

@app.get("/")
def read_root():
    return {"message": "🎉 Welcome to the Quiz API!"}

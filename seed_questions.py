from app.database import SessionLocal
from app.models import Question
from mathQs import math_questions
from physics import physics_questions
from chemistry import chemistry_questions
from general_knowledge import general_knowledge_questions

topic_map = {
    "Math": math_questions,
    "Physics": physics_questions,
    "Chemistry": chemistry_questions,
    "GK": general_knowledge_questions
}

db = SessionLocal()

for topic, questions in topic_map.items():
    for q in questions:
        # Convert options to individual fields
        opt_map = {opt[0]: opt[3:].strip() for opt in q['options']}
        db_q = Question(
            topic=topic,
            question=q['question'],
            option_a=opt_map.get("A", ""),
            option_b=opt_map.get("B", ""),
            option_c=opt_map.get("C", ""),
            option_d=opt_map.get("D", ""),
            answer=q['answer'],
        )
        db.add(db_q)

db.commit()
db.close()
print("✅ Questions seeded successfully.")

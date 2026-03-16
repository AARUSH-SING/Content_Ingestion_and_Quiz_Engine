from fastapi import FastAPI, HTTPException, Query, Depends
from sqlalchemy.orm import Session
from typing import List
import json
import os
from datetime import datetime
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()

from . import models, schemas, crud
from .database import SessionLocal, engine
from .pdf_ingestion import process_file
from .quiz_generation import generate_questions
from .adaptive_logic import adjust_difficulty

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Peblo Mini Content Quiz Engine")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
async def root():
    return {"message": "Peblo Quiz Engine API", "docs": "/docs", "redoc": "/redoc"}

@app.post("/ingest", response_model=dict)
async def ingest_content(request: schemas.IngestRequest, db: Session = Depends(get_db)):
    file_path = f"pdfs/{request.filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    source_id = str(uuid.uuid4())
    source = {
        "id": source_id,
        "filename": request.filename,
        "grade": request.grade,
        "subject": request.subject,
        "topic": request.topic
    }
    crud.create_source(db, source)
    chunks = process_file(file_path, source_id)
    for chunk in chunks:
        crud.create_chunk(db, chunk)
    return {"source_id": source_id, "chunks": len(chunks)}

@app.post("/generate-quiz", response_model=dict)
async def generate_quiz_endpoint(request: schemas.GenerateQuizRequest, db: Session = Depends(get_db)):
    chunks = db.query(models.Chunk).filter(models.Chunk.source_id == request.source_id).all()
    questions = []
    for chunk in chunks:
        qs = generate_questions(chunk.text, chunk.id, num_questions=2)
        for q in qs:
            crud.create_question(db, q)
            questions.append(q)
    return {"questions_generated": len(questions)}

@app.get("/quiz", response_model=List[dict])
async def get_quiz(topic: str = Query(None), difficulty: str = Query(None), limit: int = Query(10), db: Session = Depends(get_db)):
    questions = crud.get_questions(db, topic=topic, difficulty=difficulty, limit=limit)
    result = []
    for q in questions:
        q_dict = {
            "id": q.id,
            "chunk_id": q.chunk_id,
            "question": q.question,
            "type": q.type,
            "options": json.loads(q.options) if q.options else None,
            "answer": q.answer,
            "difficulty": q.difficulty
        }
        result.append(q_dict)
    return result

@app.post("/submit-answer", response_model=schemas.AnswerResponse)
async def submit_answer(submission: schemas.AnswerSubmission, db: Session = Depends(get_db)):
    question = db.query(models.Question).filter(models.Question.id == submission.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    is_correct = submission.selected_answer.lower().strip() == question.answer.lower().strip()
    student = crud.get_student(db, submission.student_id)
    if not student:
        student = crud.create_student(db, submission.student_id)
    crud.submit_answer(db, {
        "student_id": submission.student_id,
        "question_id": submission.question_id,
        "selected_answer": submission.selected_answer,
        "is_correct": is_correct,
        "submitted_at": datetime.utcnow()
    })
    new_difficulty = adjust_difficulty(student.current_difficulty, is_correct)
    crud.update_student_difficulty(db, submission.student_id, new_difficulty)
    return {
        "is_correct": is_correct,
        "correct_answer": question.answer,
        "new_difficulty": new_difficulty
    }
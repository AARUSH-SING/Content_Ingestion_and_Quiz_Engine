from sqlalchemy.orm import Session
from .models import Source, Chunk, Question, Student, Answer
import json

def create_source(db: Session, source: dict):
    db_source = Source(**source)
    db.add(db_source)
    db.commit()
    db.refresh(db_source)
    return db_source

def create_chunk(db: Session, chunk: dict):
    db_chunk = Chunk(**chunk)
    db.add(db_chunk)
    db.commit()
    db.refresh(db_chunk)
    return db_chunk

def create_question(db: Session, question: dict):
    db_question = Question(**question)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question

def get_questions(db: Session, topic: str = None, difficulty: str = None, limit: int = 10):
    query = db.query(Question)
    if topic:
        query = query.join(Chunk).join(Source).filter(Source.topic == topic)
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    return query.limit(limit).all()

def get_student(db: Session, student_id: str):
    return db.query(Student).filter(Student.id == student_id).first()

def create_student(db: Session, student_id: str):
    student = Student(id=student_id)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def submit_answer(db: Session, answer: dict):
    db_answer = Answer(**answer)
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer

def update_student_difficulty(db: Session, student_id: str, new_difficulty: str):
    student = db.query(Student).filter(Student.id == student_id).first()
    if student:
        student.current_difficulty = new_difficulty
        db.commit()
        db.refresh(student)
    return student
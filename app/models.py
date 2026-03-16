from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class Source(Base):
    __tablename__ = "sources"
    id = Column(String, primary_key=True)
    filename = Column(String)
    grade = Column(Integer)
    subject = Column(String)
    topic = Column(String)
    chunks = relationship("Chunk", back_populates="source")

class Chunk(Base):
    __tablename__ = "chunks"
    id = Column(String, primary_key=True)
    source_id = Column(String, ForeignKey("sources.id"))
    text = Column(Text)
    source = relationship("Source", back_populates="chunks")
    questions = relationship("Question", back_populates="chunk")

class Question(Base):
    __tablename__ = "questions"
    id = Column(String, primary_key=True)
    chunk_id = Column(String, ForeignKey("chunks.id"))
    question = Column(Text)
    type = Column(String)  # MCQ, True/False, Fill
    options = Column(Text)  # JSON string for options
    answer = Column(String)
    difficulty = Column(String)
    chunk = relationship("Chunk", back_populates="questions")

class Student(Base):
    __tablename__ = "students"
    id = Column(String, primary_key=True)
    current_difficulty = Column(String, default="easy")

class Answer(Base):
    __tablename__ = "answers"
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String, ForeignKey("students.id"))
    question_id = Column(String, ForeignKey("questions.id"))
    selected_answer = Column(String)
    is_correct = Column(Boolean)
    submitted_at = Column(DateTime)
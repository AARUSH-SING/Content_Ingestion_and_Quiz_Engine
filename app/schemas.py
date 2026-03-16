from pydantic import BaseModel
from typing import List, Optional

class ChunkSchema(BaseModel):
    id: str
    source_id: str
    text: str

class QuestionSchema(BaseModel):
    id: str
    chunk_id: str
    question: str
    type: str
    options: Optional[List[str]] = None
    answer: str
    difficulty: str

class QuizRequest(BaseModel):
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    limit: int = 10

class AnswerSubmission(BaseModel):
    student_id: str
    question_id: str
    selected_answer: str

class AnswerResponse(BaseModel):
    is_correct: bool
    correct_answer: str
    new_difficulty: str

class IngestRequest(BaseModel):
    filename: str
    grade: int
    subject: str
    topic: str

class GenerateQuizRequest(BaseModel):
    source_id: str
    num_questions: int = 10
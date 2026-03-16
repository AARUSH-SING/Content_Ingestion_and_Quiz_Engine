# Peblo Mini Content Quiz Engine

This is a backend system for ingesting educational content from PDFs, generating quiz questions using LLM, and serving adaptive quizzes.

## Architecture

- **Content Ingestion**: Extracts text from files, cleans and chunks it.
- **Quiz Generation**: Uses OpenAI GPT to generate MCQ, True/False, Fill questions.
- **Storage**: SQLite database for sources, chunks, questions, students, answers.
- **API**: FastAPI endpoints for ingestion, generation, retrieval, submission.
- **Adaptive Logic**: Adjusts difficulty based on performance.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Set environment variables: Copy .env.example to .env and fill in LLM_API_KEY.
3. Run the server: `uvicorn app.main:app --reload`

## Endpoints

- POST /ingest: Ingest a file (provide filename, grade, subject, topic)
- POST /generate-quiz: Generate questions for a source
- GET /quiz: Get questions with filters
- POST /submit-answer: Submit answer and get feedback

## Demo

1. Ingest the provided PDFs (as text files in pdfs/)
2. Generate quizzes
3. Retrieve and answer questions
4. Observe difficulty adjustment

## Database Schema

- sources: id, filename, grade, subject, topic
- chunks: id, source_id, text
- questions: id, chunk_id, question, type, options, answer, difficulty
- students: id, current_difficulty
- answers: id, student_id, question_id, selected_answer, is_correct, submitted_at
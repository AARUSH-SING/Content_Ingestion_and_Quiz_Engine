import json
import uuid
import os
from openai import OpenAI

def generate_questions(chunk_text, chunk_id, num_questions=3):
    prompt = f"""
    Based on the following educational content, generate {num_questions} quiz questions of different types: Multiple Choice (MCQ), True/False, and Fill in the blank.

    Content: {chunk_text}

    For each question, output in this format:
    {{
        "question": "Question text",
        "type": "MCQ" or "True/False" or "Fill",
        "options": ["A", "B", "C", "D"] for MCQ, null for others,
        "answer": "Correct answer",
        "difficulty": "easy" or "medium" or "hard"
    }}

    Output a JSON array of {num_questions} such objects.
    Ensure questions are relevant and answers are accurate.
    """
    client = OpenAI(api_key=os.getenv("LLM_API_KEY"))
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    content = response.choices[0].message.content
    questions = json.loads(content)
    for q in questions:
        q['id'] = str(uuid.uuid4())
        q['chunk_id'] = chunk_id
        if 'options' in q and q['options']:
            q['options'] = json.dumps(q['options'])
    return questions
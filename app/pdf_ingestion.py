import os

def extract_text_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    return text

def clean_text(text):
    # Remove extra whitespaces
    text = ' '.join(text.split())
    return text

def chunk_text(text, chunk_size=200):
    # Simple word-based chunking
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = ' '.join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks

def process_file(file_path, source_id):
    text = extract_text_from_file(file_path)
    cleaned = clean_text(text)
    chunks = chunk_text(cleaned)
    chunk_objects = []
    for i, chunk in enumerate(chunks):
        chunk_id = f"{source_id}_CH_{i+1:02d}"
        chunk_objects.append({
            "id": chunk_id,
            "source_id": source_id,
            "text": chunk
        })
    return chunk_objects
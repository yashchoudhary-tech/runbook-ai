from openai import OpenAI
from app.database import SessionLocal
from app.models import DocChunk
from app.chunking import chunk_text
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed(text: str) -> list[float]:
    resp = client.embeddings.create(model="text-embedding-3-small", input=text)
    return resp.data[0].embedding

def ingest_document(filename: str, raw_text: str):
    db = SessionLocal()
    chunks = chunk_text(raw_text)
    for chunk in chunks:
        vec = embed(chunk)
        db.add(DocChunk(source=filename, content=chunk, embedding=vec))
    db.commit()
    db.close()
    return len(chunks)
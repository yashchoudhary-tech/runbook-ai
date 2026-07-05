from fastapi import FastAPI, UploadFile, File
from openai import OpenAI
from app.retrieve import retrieve
from app.ingest import ingest_document
import os

app = FastAPI()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.post("/upload")
async def upload_doc(file: UploadFile = File(...)):
    raw = (await file.read()).decode("utf-8")
    count = ingest_document(file.filename, raw)
    return {"chunks_ingested": count}

@app.get("/ask")
def ask(query: str):
    chunks = retrieve(query)
    context = "\n\n".join(f"[{c.source}] {c.content}" for c in chunks)
    prompt = f"""Answer the question using ONLY the context below. Cite the source file for each fact.

Context:
{context}

Question: {query}"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return {
        "answer": resp.choices[0].message.content,
        "sources": list({c.source for c in chunks}),
    }
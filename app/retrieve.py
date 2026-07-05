from app.database import SessionLocal
from app.models import DocChunk
from app.ingest import embed

def retrieve(query: str, top_k: int = 4):
    db = SessionLocal()
    query_vec = embed(query)
    results = (
        db.query(DocChunk)
        .order_by(DocChunk.embedding.cosine_distance(query_vec))
        .limit(top_k)
        .all()
    )
    db.close()
    return results
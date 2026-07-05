from sqlalchemy import Column, Integer, String, Text
from pgvector.sqlalchemy import Vector
from app.database import Base

class DocChunk(Base):
    __tablename__ = "doc_chunks"
    id = Column(Integer, primary_key=True)
    source = Column(String)          # filename
    content = Column(Text)           # chunk text
    embedding = Column(Vector(1536)) # matches text-embedding-3-small dims
from sqlalchemy import text
from app.database import engine, Base
import app.models  # noqa

with engine.connect() as conn:
    conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    conn.commit()

Base.metadata.create_all(engine)
print("✅ pgvector extension enabled and tables created.")
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,Session

DATABASE_URL=os.getenv("DATABASE_URL","postgresql+psycopg2://app:app@localhost:5432/books")

engine=create_engine(DATABASE_URL,pool_pre_pring=True)

SessionLocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

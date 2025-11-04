from sqlalchemy import create_engine
import os
from sqlalchemy.orm import sessionmaker,declarative_base

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQLALCHEMY_DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'test.db')}"



engine = create_engine(SQLALCHEMY_DATABASE_URL,connect_args= {'check_same_thread': False})

SessionLocal = sessionmaker(bind=engine,autocommit= False, autoflush=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

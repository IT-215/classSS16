from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/student_db"

class Base(DeclarativeBase):
    pass

engine = create_engine(DATABASE_URL)

LocalSession = sessionmaker(
    autocommit= False,
    autoflush= False,
    bind= engine
)

def get_db():
    try:
        db = LocalSession()
        yield db
    finally:
        db.close()
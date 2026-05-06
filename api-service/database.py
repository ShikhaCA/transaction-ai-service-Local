from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL = "mysql+pymysql://root:1234@localhost:3306/transactions_db"
DATABASE_URL = "mysql+pymysql://root:1234@host.docker.internal:3306/transactions_db"


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()
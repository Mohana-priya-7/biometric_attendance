#SQLAlchemy is the bridge between:Python code ↔ PostgreSQL database.Without SQLAlchemy, Python cannot easily store attendance logs.
#SQLAlchemy does:Python object → SQL query → PostgreSQL
#Python cannot directly talk to PostgreSQL.SQLAlchemy translates Python → SQL.
"""WHAT THIS DOES:
connects FastAPI to PostgreSQL
allows storing attendance data
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
DATABASE_URL = "postgresql://postgres:priyajan%4026@localhost:5432/biometricdb"
#%40 is 
engine =create_engine(DATABASE_URL)
#Engine is connection object.Engine connects Python to PostgreSQL.
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)
#bind=engine means:Session will use this engine to connect to PostgreSQL.Without bind=engine → session doesn't know which database to connect.
#Flush:Temporary send to database.Commit:Permanent save to database.
Base=declarative_base()
#Engine is connection object.Engine connects Python to PostgreSQL.                                                    
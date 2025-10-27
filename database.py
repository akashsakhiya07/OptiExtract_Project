from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Path of the local SQLite database file
SQLALCHEMY_DATABASE_URL = "sqlite:///./files_metadata.db"

# Creating the database engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# This will be used to open a connection with the database whenever needed
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all the models in the project
Base = declarative_base()

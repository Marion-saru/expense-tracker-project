from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base= declarative_base()    # the base class for the database tables 
engine = create_engine("sqlite:///expenses.db") 
SessionLocal = sessionmaker(bind=engine) # Create a session factory

def initialize_db():
    """Initialize the database by creating all tables defined in our SQLAlchemy models"""
   
    Base.metadata.create_all(bind=engine)
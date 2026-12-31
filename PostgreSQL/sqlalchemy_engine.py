# Question: What is sqlalchemy?
# Answer: SQLAlchemy is a popular SQL toolkit and Object-Relational Mapping (ORM) library for Python. 
# It provides a set of high-level API for connecting to relational databases, executing SQL queries, 
# and managing database schema. 
# SQLAlchemy allows developers to work with databases in a more Pythonic way, 
# abstracting away the complexities of raw SQL while still providing the flexibility to write custom SQL when needed. 
# It supports multiple database backends, including PostgreSQL, MySQL, SQLite, and others.
import os
from sqlalchemy import create_engine, URL, text
from dotenv import load_dotenv

load_dotenv()

def create_sqlalchemy_engine():
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(database_url, echo=False)  # echo=True enables logging of SQL statements executed by SQLAlchemy, which can be useful for debugging and understanding the generated SQL queries.
    #create_engine() is a function provided by SQLAlchemy that creates a new Engine instance. 
    # It does not establish a connection to the database immediately but prepares the engine for future connections.
    # engine.connect() is a method that establishes a connection to the database using the engine.

    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database(), current_user;"))
        db_info = result.fetchone()
        #print(f"Connected to database: {db_info[0]}, user: {db_info[1]}")
        print(db_info)
    return engine


if __name__ == "__main__":
    engine = create_sqlalchemy_engine() # engine is the main entry point for interacting with the database using SQLAlchemy. It provides a high-level interface for executing SQL queries, managing transactions, and working with database connections.
    # You can now use the 'engine' object to interact with the PostgreSQL database using SQLAlchemy.
import os
from sqlalchemy.engine import url
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

def create_sqlalchemy_engine():
    url = url.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(url, echo=True)  # echo=True enables logging of SQL statements executed by SQLAlchemy, which can be useful for debugging and understanding the generated SQL queries.

    print("SQLAlchemy Engine created successfully!")
    return engine

print("SQLAlchemy Engine created successfully!")

if __name__ == "__main__":
    engine = create_sqlalchemy_engine()
    # You can now use the 'engine' object to interact with the PostgreSQL database using SQLAlchemy.
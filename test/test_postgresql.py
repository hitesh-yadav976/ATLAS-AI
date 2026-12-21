import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError("DATABASE_URL is missing from .env")

try:
    connection = psycopg2.connect(database_url)
    cursor = connection.cursor()

    cursor.execute("SELECT version();")
    version = cursor.fetchone()

    print("PostgreSQL connection successful!")
    print("Database version:", version[0])

    cursor.close()
    connection.close()

except Exception as e:
    print("PostgreSQL connection failed!")
    print("Error:", e)
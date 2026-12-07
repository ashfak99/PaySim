import psycopg2
from psycopg2.extras import RealDictCursor
from src.core.config import settings

def get_db_connection():
    try:
        conn = psycopg2.connect(
            settings.DATABASE_URL,
            cursor_factory=RealDictCursor # Isse data direct Python dictionaries ki tarah milta hai
        )
        return conn
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise e
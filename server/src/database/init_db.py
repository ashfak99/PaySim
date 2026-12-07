import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from src.core.config import settings

def create_database_if_not_exists():
    try:
        conn = psycopg2.connect(
            user=settings.db_user,
            password=settings.db_password,
            host=settings.db_host,
            port=settings.db_port,
            dbname="postgres" 
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()

        cursor.execute(f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = '{settings.db_name}'")
        exists = cursor.fetchone()

        if not exists:
            cursor.execute(f"CREATE DATABASE {settings.db_name}")
            print(f"Database '{settings.db_name}' successfully created!")
        
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error while checking/creating database: {e}")

def create_tables():
    try:
        conn = psycopg2.connect(
            settings.DATABASE_URL
        )
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                account_id VARCHAR(50) PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                username VARCHAR(100) NOT NULL UNIQUE,
                email VARCHAR(100) NOT NULL,
                phone VARCHAR(10) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS funds (
                fund_id SERIAL PRIMARY KEY,
                account_id VARCHAR(50) REFERENCES users(account_id) ON DELETE CASCADE,
                balance NUMERIC(12, 2) DEFAULT 0.00,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        conn.commit()
        cursor.close()
        conn.close()
        print("Tables ('users', 'funds') verified/created successfully!")

    except Exception as e:
        print(f"Error while creating tables: {e}")

def init_db():
    create_database_if_not_exists()
    create_tables()
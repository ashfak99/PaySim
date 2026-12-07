import psycopg2
from psycopg2 import sql
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from src.core.config import settings


def create_database_if_not_exists():
    conn = None
    cursor = None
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

        cursor.execute(
            "SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s",
            (settings.db_name,),
        )
        exists = cursor.fetchone()

        if not exists:
            cursor.execute(
                sql.SQL("CREATE DATABASE {}").format(sql.Identifier(settings.db_name))
            )
            print(f"Database '{settings.db_name}' successfully created!")

    except Exception as e:
        print(f"Error while checking/creating database: {e}")
        raise
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()

def create_tables():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(settings.DATABASE_URL)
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
                account_id VARCHAR(50) NOT NULL REFERENCES users(account_id) ON DELETE CASCADE,
                balance NUMERIC(12, 2) NOT NULL DEFAULT 0.00 CHECK (balance >= 0),
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS funds_account_id_unique
            ON funds(account_id);
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transfers (
                transfer_id VARCHAR(50) PRIMARY KEY,
                sender_account_id VARCHAR(50) NOT NULL,
                receiver_account_id VARCHAR(50) NOT NULL,
                amount NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CHECK (sender_account_id <> receiver_account_id)
            );
        """)

        conn.commit()
        print("Database tables verified/created successfully!")

    except Exception as e:
        print(f"Error while creating tables: {e}")
        raise
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()


def init_db():
    create_database_if_not_exists()
    create_tables()
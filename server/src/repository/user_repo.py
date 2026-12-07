from src.database.database import get_db_connection
from src.model.user_model import User

def open_user_account(user: User):
    conn = get_db_connection()
    cursor = conn.cursor()

    try :
        cursor.execute("""
            INSERT INTO users (account_id, name, username, email, phone)
            VALUES (%s,%s,%s,%s,%s)
            """,
            (user.account_no,user.name,user.username,user.email,user.phone)
        )

        cursor.execute("""
            INSERT INTO funds (account_id, balance)
            VALUES (%s, %s)
            """,
            (user.account_no,1000.00)
        )

        conn.commit()
        return user.account_no
    
    except Exception as e:
        conn.rollback()
        print(f"eRROR opening account : {e}")
        raise e
    finally:
        cursor.close()
        conn.close()


def close_user_account(account_no):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT account_id FROM users WHERE account_id=%s",(account_no,))
        user=cursor.fetchone()

        if not user:
            raise ValueError("User not found")

        cursor.execute("DELETE FROM users WHERE account_id=%s",(account_no,))
        conn.commit()

        return "Account successfully closed."
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()


def display_account(account_no):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT account_id, name, username, email, phone FROM users WHERE account_id=%s",(account_no,))
        row = cursor.fetchone()

        if not row:
            raise ValueError("User not found")

        return User(
            account_no=row['account_id'],
            name = row['name'],
            username=row['username'],
            email=row['email'],
            phone=row['phone']
        )
    except Exception as e:
        print(f"Error while fetching acccount : {e}")
        raise e
    finally:
        cursor.close()
        conn.close()

def get_user_by_username(username:str):
    conn = get_db_connection()
    cursor=conn.cursor()

    try:
        cursor.execute("SELECT account_id, name, username, email, phone FROM users WHERE username=%s",(username,))
        row=cursor.fetchone()

        if not row:
            raise ValueError("User not found")

        return User(
            account_no=row['account_id'],
            name=row['name'],
            email=row['email'],
            username=row['username'],
            phone=row['phone']
        )
    except Exception as e:
        print(f"Error while fetching account details by username: {e}")
        raise e
    finally:
        cursor.close()
        conn.close()
from src.model.fund_model import Fund
from src.database.database import get_db_connection

def check_account_balance(account_no):
    conn=get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT account_id, balance FROM funds WHERE account_id=%s",(account_no,))

        row=cursor.fetchone()

        if not row:
            raise ValueError("User not found.")

        return Fund(
            account_no=row['account_id'],
            balance=row['balance']
        )
    except Exception as e:
        print(f"Error balance checking : {e}")
        raise e
    finally:
        cursor.close()
        conn.close()
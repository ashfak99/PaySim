from src.model.user_model import User
from src.model.fund_model import Fund, Transfer
from src.database.database import get_db_connection

def get_transaction_history(account_id:str) :
    conn=get_db_connection()
    cursor=conn.cursor()

    try:
        cursor.execute("""
        SELECT * FROM transfers 
        WHERE sender_account_id=%s OR receiver_account_id=%s
        """,(account_id,account_id))

        rows=cursor.fetchmany()

        if not rows:
            raise ValueError("Transaction history not found")

        return [Transfer(
            row['transfer_id'],
            row['sender_account_id'],
            row['receiver_account_id'],
            row['amount'],
            row['created_at']
        ) for row in rows]
    except Exception as e:
        print("Error: While fetching transaction history through account no")
        raise str(e)
    finally:
        cursor.close()
        conn.close()
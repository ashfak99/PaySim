from decimal import Decimal

from src.model.fund_model import Fund
from src.model.fund_model import Transfer
from src.database.database import get_db_connection
from src.utils._id_generator import generate_transaction_number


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


def transfer_funds(sender_account: str, receiver_account: str, amount: Decimal) -> Transfer:
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT account_id, balance
            FROM funds
            WHERE account_id IN (%s, %s)
            ORDER BY account_id
            FOR UPDATE
            """,
            (sender_account, receiver_account),
        )
        balances = {row["account_id"]: row["balance"] for row in cursor.fetchall()}

        if sender_account not in balances or receiver_account not in balances:
            raise ValueError("Sender or receiver account not found.")
        if balances[sender_account] < amount:
            raise ValueError("Insufficient funds.")
        if balances[receiver_account] + amount > Decimal("9999999999.99"):
            raise ValueError("Receiver balance would exceed the supported limit.")

        cursor.execute(
            """
            UPDATE funds
            SET balance = balance - %s, updated_at = CURRENT_TIMESTAMP
            WHERE account_id = %s
            """,
            (amount, sender_account),
        )
        cursor.execute(
            """
            UPDATE funds
            SET balance = balance + %s, updated_at = CURRENT_TIMESTAMP
            WHERE account_id = %s
            """,
            (amount, receiver_account),
        )

        transfer_id = generate_transaction_number()
        cursor.execute(
            """
            INSERT INTO transfers (transfer_id, sender_account_id, receiver_account_id, amount)
            VALUES (%s, %s, %s, %s)
            RETURNING created_at
            """,
            (transfer_id, sender_account, receiver_account, amount),
        )
        created_at = cursor.fetchone()["created_at"]
        conn.commit()

        return Transfer(
            transfer_id=transfer_id,
            sender_account=sender_account,
            receiver_account=receiver_account,
            amount=amount,
            date=created_at,
        )
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()
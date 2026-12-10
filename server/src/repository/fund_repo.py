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

def transfer_fund_through_username(
    sender_username: str, receiver_username: str, amount: Decimal
) -> Transfer:
    if amount <= Decimal("0"):
        raise ValueError("Transfer amount must be greater than zero.")

    if sender_username == receiver_username:
        raise ValueError("Sender and receiver cannot be the same user.")

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT account_id, username
            FROM users
            WHERE username IN (%s, %s)
            """,
            (sender_username, receiver_username),
        )
        username_to_account = {
            row["username"]: row["account_id"] for row in cursor.fetchall()
        }

        if sender_username not in username_to_account or receiver_username not in username_to_account:
            raise ValueError("Sender or Receiver not found.")

        sender_account_id = username_to_account[sender_username]
        receiver_account_id = username_to_account[receiver_username]

        cursor.execute(
            """
            SELECT account_id, balance
            FROM funds
            WHERE account_id IN (%s, %s)
            ORDER BY account_id
            FOR UPDATE
            """,
            (sender_account_id, receiver_account_id),
        )
        balances = {row["account_id"]: row["balance"] for row in cursor.fetchall()}

        if sender_account_id not in balances or receiver_account_id not in balances:
            raise ValueError("Sender or receiver fund account not found.")

        if balances[sender_account_id] < amount:
            raise ValueError("Insufficient Balance")

        if balances[receiver_account_id] + amount > Decimal("9999999999.99"):
            raise ValueError("Receiver balance would exceed the supported limit.")

        cursor.execute(
            """
            UPDATE funds
            SET balance = balance - %s, updated_at = CURRENT_TIMESTAMP
            WHERE account_id = %s
            """,
            (amount, sender_account_id),
        )

        cursor.execute(
            """
            UPDATE funds
            SET balance = balance + %s, updated_at = CURRENT_TIMESTAMP
            WHERE account_id = %s
            """,
            (amount, receiver_account_id),
        )

        transfer_id = generate_transaction_number()

        cursor.execute(
            """
            INSERT INTO transfers (transfer_id, sender_account_id, receiver_account_id, amount)
            VALUES (%s, %s, %s, %s)
            RETURNING created_at
            """,
            (transfer_id, sender_account_id, receiver_account_id, amount),
        )
        created_at = cursor.fetchone()["created_at"]

        conn.commit()

        return Transfer(
            transfer_id=transfer_id,
            sender_account=sender_account_id,
            receiver_account=receiver_account_id,
            amount=amount,
            date=created_at,
        )
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def check_account_balance_through_username(username:str):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT account_id FROM users WHERE username=%s",(username,))

        row=cursor.fetchone()
        
        if not row:
            raise ValueError("User not found")

        account_id=row['account_id']
        
        cursor.execute("SELECT balance FROM funds WHERE account_id=%s",(account_id,))

        bal = cursor.fetchone()
        
        if not bal:
            raise ValueError("Funds not found")

        return Fund(
            account_no=account_id,
            balance=bal['balance']
        )
    except Exception as e:
        print(f"Error While Balance checking through username : {e}")
        raise e
    finally:
        cursor.close()
        conn.close()
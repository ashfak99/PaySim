from datetime import datetime
from decimal import Decimal


class Fund:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def __str__(self):
        return (f"Balance Details:\n"
                f"Account No : {self.account_no}\n"
                f"Balance      : {self.balance}")
    
class TransferRequest:
    def __init__(self, sender_account: str, receiver_account: str, amount: Decimal):
        self.sender = sender_account
        self.receiver = receiver_account
        self.amount = amount

class Transfer:
    def __init__(
        self,
        transfer_id: str,
        sender_account: str,
        receiver_account: str,
        amount: Decimal,
        date: datetime,
    ):
        self.transfer_id = transfer_id
        self.sender = sender_account
        self.receiver = receiver_account
        self.amount = amount
        self.date = date

    def __str__(self):
        return (f"Transfer Details :\n"
                f"Transfer Id: {self.transfer_id}\n"
                f"Sender Account No: {self.sender}\n"
                f"Receiver Account No: {self.receiver}\n"
                f"Transfer Amount : {self.amount}\n"
                f"Trasfer Date : {self.date}")

class User:
    def __init__(self, account_no, name, pin, balance=0):
        self.account_no = account_no
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []


class Transaction:
    def __init__(self, t_type, amount, timestamp):
        self.t_type = t_type
        self.amount = amount
        self.timestamp = timestamp

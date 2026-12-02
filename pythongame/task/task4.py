class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def check_balance(self):
        print("Account Holder:", self.name)
        print("Current Balance:", self.balance)

    def close_account(self):
        self.balance = 0
        print("Account closed successfully!")
        print("Balance:", self.balance)

b1 = BankAccount("Devidas", 5000)

b1.check_balance()

b1.close_account()
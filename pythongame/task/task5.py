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


class SavingsAccount(BankAccount):

    def __init__(self, name, balance, interest_rate):
        super().__init__(name, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance = self.balance + interest

        print("Interest Added:", interest)
        print("Updated Balance:", self.balance)


s1 = SavingsAccount("Devidas", 10000, 5)

s1.check_balance()

s1.apply_interest()

s1.check_balance()
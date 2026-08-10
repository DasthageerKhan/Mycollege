from abc import ABC, abstractmethod

class person(ABC):
    @abstractmethod

    def display(self):
        pass

class BankAccount(person):
    total_acount = 0

    def __init__(self, name,account_no,balance):
        super().__init__(name)
        self.account_no = account_no
        self.balance = balance

        BankAccount.total_acount += 1

    def get_balance(self):
        return self.balance

    def set_balance(self, amount):
        if amount > 0:
            self.balance = amount
        else:
            print("Amount must be positive")


    def deposit(self, amount):
        self.balance += amount
        print("amount deposited successfully ")

    def withdraw(self, amount):
        if amount > self.balance:
            print("insufficient balance")
        else:
            self.balance -= amount
            print("amount withdrawn successfully ")

    def display(self):
        print("account number : ", self.account_no)
        print("account holder name :",self.name)
        print("balance : ",self.balance)

        @staticmethod
        def bank_rules():
            print("bank rules")
            print("minimum balance : 1000")
            print("")

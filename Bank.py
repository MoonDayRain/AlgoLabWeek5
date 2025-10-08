class BankAccount:
    bank_name = "Rain National Bank 🏦"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited Rp{amount}. New balance: Rp{self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{self.owner} withdrew Rp{amount}. Remaining balance: Rp{self.balance}")
        else:
            print(f"❌ Withdrawal failed for {self.owner}: insufficient funds. Broke owner")

    def show_balance(self):
        print(f"{self.owner}'s balance: Rp{self.balance}")


acc1 = BankAccount("Rain", 100000)
acc2 = BankAccount("Adi", 50000)

print(f"Welcome to {BankAccount.bank_name}\n")

acc1.deposit(25000)
acc1.withdraw(40000)
acc1.show_balance()

print() 

acc2.deposit(15000)
acc2.withdraw(70000) 
acc2.show_balance()

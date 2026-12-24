class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder  # Public
        self.__balance = balance              # Private

    # Getter method
    def get_balance(self):
        return self.__balance

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Invalid deposit amount")

    # Withdraw method
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance or invalid amount")


# Creating object
account = BankAccount("Nandhini", 10000)

# Accessing public variable
print("Account Holder:", account.account_holder)

# Accessing balance through getter
print("Initial Balance:", account.get_balance())

# Deposit
account.deposit(5000)

# Withdraw
account.withdraw(2000)

# Final balance
print("Final Balance:", account.get_balance())
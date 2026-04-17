'''A base class BankAccount with private attributes __account_number, __balance, and __holder_name.

Methods:

deposit(amount) → increases balance.

withdraw(amount) → decreases balance if sufficient funds.

get_balance() → returns balance (use encapsulation to access the private variable).

Two subclasses:

SavingsAccount → adds an interest_rate and a method add_interest().

CurrentAccount → allows overdraft (negative balance up to a limit).

Demonstrate polymorphism by calling a common method (like account_summary()) for both account types showing different details.'''

class BankAccount:
    def __init__(self, account_number, holder_name):
        self.__account_number = account_number
        self.__balance = 0.0
        self.__holder_name = holder_name

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount:.2f}. New balance: ${self.__balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: ${amount:.2f}. New balance: ${self.__balance:.2f}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance
    
    def get_account_number(self):
        return self.__account_number
    
    def get_holder_name(self):
        return self.__holder_name
    
    def set_balance(self, amount):
        self.__balance = amount

    def account_summary(self):
        return f"Account Number: {self.__account_number}, Holder Name: {self.__holder_name}, Balance: ${self.__balance:.2f}"
    
class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, interest_rate):
        super().__init__(account_number, holder_name)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)
        print(f"Added interest: ${interest:.2f}. New balance: ${self.get_balance():.2f}")

    def account_summary(self):
        base_summary = super().account_summary()
        return f"{base_summary}, Interest Rate: {self.interest_rate}%"
    
class CurrentAccount(BankAccount):
    def __init__(self, account_number, holder_name, overdraft_limit):
        super().__init__(account_number, holder_name)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount > 0 and (self.get_balance() - amount) >= -self.overdraft_limit:
            new_balance = self.get_balance() - amount
            # Use the setter method for proper encapsulation
            self.set_balance(new_balance)
            print(f"Withdrew: ${amount:.2f}. New balance: ${self.get_balance():.2f}")
        else:
            print("Withdrawal exceeds overdraft limit or invalid amount.")

    def account_summary(self):
        base_summary = super().account_summary()
        return f"{base_summary}, Overdraft Limit: ${self.overdraft_limit:.2f}"


# Demonstration of the Bank Account System
print("=" * 60)
print("BANK ACCOUNT SYSTEM DEMONSTRATION")
print("=" * 60)

# Create different types of accounts
print("\n1. Creating Accounts:")
savings = SavingsAccount("SA123", "Alice Johnson", 5.0)
current = CurrentAccount("CA456", "Bob Smith", 500.0)

print(f"Created Savings Account: {savings.get_account_number()}")
print(f"Created Current Account: {current.get_account_number()}")

# Demonstrate basic operations
print("\n2. Basic Operations:")
print("\nSavings Account Operations:")
savings.deposit(1000)
savings.add_interest()
savings.withdraw(200)

print("\nCurrent Account Operations:")
current.deposit(300)
current.withdraw(600)  # This will go into overdraft
current.withdraw(200)  # This should work within overdraft limit

# Demonstrate polymorphism
print("\n3. Polymorphism Demonstration:")
print("Calling account_summary() on different account types:")
print("-" * 50)

accounts = [savings, current]
for i, account in enumerate(accounts, 1):
    print(f"Account {i}: {account.account_summary()}")

# Demonstrate different behaviors through polymorphism
print("\n4. Different Behaviors Through Polymorphism:")
print("-" * 50)

def process_account(account):
    """Function that demonstrates polymorphism"""
    print(f"\nProcessing {type(account).__name__}:")
    print(f"Current balance: ${account.get_balance():.2f}")
    
    if isinstance(account, SavingsAccount):
        print("This is a Savings Account - adding interest...")
        account.add_interest()
    elif isinstance(account, CurrentAccount):
        print(f"This is a Current Account with overdraft limit: ${account.overdraft_limit:.2f}")
        print("Attempting withdrawal beyond normal balance...")
        account.withdraw(100)
    
    print(f"Final balance: ${account.get_balance():.2f}")

# Process each account type
for account in accounts:
    process_account(account)

print("\n5. Error Handling Examples:")
print("-" * 50)

# Test error conditions
print("Testing invalid operations:")
savings.deposit(-100)  # Invalid deposit
savings.withdraw(2000)  # Insufficient funds
current.withdraw(1000)  # Exceeds overdraft limit

print("\n" + "=" * 60)
print("DEMONSTRATION COMPLETE")
print("=" * 60)

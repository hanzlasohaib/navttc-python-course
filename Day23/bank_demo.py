"""
Bank Account System - Demonstration Script

This script demonstrates the usage of the Bank Account classes
with inheritance, encapsulation, and polymorphism.
"""

from bankAccount import BankAccount, SavingsAccount, CurrentAccount

def main():
    print("Bank Account System - Interactive Demo")
    print("=" * 50)
    
    # Create accounts
    print("\nCreating accounts...")
    savings = SavingsAccount("SA001", "John Doe", 3.5)
    current = CurrentAccount("CA001", "Jane Smith", 1000.0)
    
    # Demonstrate encapsulation
    print("\n1. Encapsulation Demo:")
    print(f"Account holder: {savings.get_holder_name()}")
    print(f"Account number: {savings.get_account_number()}")
    print(f"Current balance: ${savings.get_balance():.2f}")
    
    # Demonstrate inheritance and method overriding
    print("\n2. Inheritance Demo:")
    print("Savings Account operations:")
    savings.deposit(5000)
    savings.add_interest()
    
    print("\nCurrent Account operations:")
    current.deposit(2000)
    current.withdraw(2500)  # Goes into overdraft
    
    # Demonstrate polymorphism
    print("\n3. Polymorphism Demo:")
    accounts = [savings, current]
    
    def show_account_info(account):
        """This function demonstrates polymorphism"""
        print(f"\n{type(account).__name__} Summary:")
        print(account.account_summary())
        
        # Different behavior based on account type
        if isinstance(account, SavingsAccount):
            print("-> This account earns interest!")
        elif isinstance(account, CurrentAccount):
            print("-> This account allows overdraft!")
    
    for account in accounts:
        show_account_info(account)
    
    # Demonstrate error handling
    print("\n4. Error Handling Demo:")
    print("Testing invalid operations:")
    savings.deposit(-100)
    savings.withdraw(10000)
    current.withdraw(2000)  # Would exceed overdraft limit

if __name__ == "__main__":
    main()

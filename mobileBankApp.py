'''
This is a mini mobile bank app backend using python oop
This simple banking system allows users to:
1. Create Accounts
2. Deposit Money
3. Withdraw Money
4. Track transcations
note: The money for this project is in Sierra Leone Leones (Le)

sign-- Sallu Sidikie
'''

# Creating BankAccount class
class BankAccount:
    def __init__(self, account_name, initial_balance=0):
        self.account_name = account_name
        self.balance = initial_balance
        self.history = []

    #Deposit Features
    def deposit(self, amount):
        self.balance += amount
        self.history.append(f"Amount deposited : Le {amount}")

    #Withdraw
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrawn: Le {amount}")
            return "Success"
        else:
            self.history.append(f"Failed withdrawal attempt: Le {amount}")
            return "Insufficient funds"
        
    #Account Balance
    def show_balance(self):
        return self.balance
    
    # Transaction logs
    def show_history(self):
        return self.history

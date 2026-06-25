from mobileBankApp import BankAccount

#case1
account1 = BankAccount("Jado", 100)
account1.deposit(50)
account1.withdraw(20)

print(f"Hello {account1.account_name} Your account Balance : Le {account1.show_balance()}")

for history in account1.show_history():
    print(history)

print("***********************************")

#case2
account2 = BankAccount("Lemind", 100)
account2.deposit(1000000)
account2.withdraw(400)

print(f"Hello {account2.account_name} Your account Balance : Le {account2.show_balance()}")

for history in account2.show_history():
    print(history)

print("\n***********************")

#case3
account3 =BankAccount("Balu", 100)
account3.deposit(20)
account3.withdraw(4000)

print(f"Hello {account3.account_name} Your account Balance : Le {account3.show_balance()}")

for history in account3.show_history():
    print(history)
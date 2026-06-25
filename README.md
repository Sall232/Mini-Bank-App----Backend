# 🏦 Mini Bank App

A simple banking application built with Python using Object-Oriented Programming (OOP). This project allows users to perform basic banking operations such as deposits, withdrawals, and balance inquiries through a command-line interface.

## Features

* Create a bank account
* Deposit money
* Withdraw money
* Check account balance
* View account information
* Prevent withdrawals when funds are insufficient
* Built using Python OOP principles

## Project Structure

```text
mini-bank-app/
│
├── mobileBankApp.py
├── main.py
└── README.md
```

## How It Works

The application consists of:

* **mobileBankApp.py**– Contains the `BankAccount` class and banking logic.
* **main.py** – Runs the application and provides the user interface.

## Example Usage

```python
account = BankAccount("Sallu Sidikie", 1000)

account.deposit(500)
account.withdraw(200)

print(account.balance)
```

## Running the Application

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Navigate to the project directory:

```bash
cd YOUR_REPOSITORY
```

Run the application:

```bash
python main.py
```

## Sample Output

```text
====== MINI BANK APP ======

1. Deposit
2. Withdraw
3. Check Balance
4. Transaction history
5. Exit

Enter your choice:
```

## Concepts Demonstrated

* Classes and Objects
* Constructors (`__init__`)
* Instance Attributes
* Methods
* Encapsulation
* User Input Handling
* Basic Banking Logic

## Future Enhancements

* Multiple accounts
* Transaction history
* File/database storage
* PIN authentication
* Graphical User Interface (GUI)

## Author

Sallu Sidikie

## License

This project is available for educational purposes.

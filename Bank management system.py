import json
import time as tm
import os
try:
    print('=================Welcome to our bank====================')
    name = input('Enter your name: ')
    pwd = input('Enter your password: ')
    print('Your account has been created')
    print(f"\n===============Welcome {name} we are glad to meet you ================== ")
    print('1.Create a new account')
    print('2.Login')
    print('3.Deposit')
    print('4.Withdraw')
    print('5.Transfer')
    print('6.Balance')
    print('7. Transaction')
    print('8.Exit')
    print('Enter what you want to do:')

    class BankAccount:


        if not os.path.exists("transactions.json"):
            with open("transactions.json", "w") as file:
                json.dump([], file)
            def __init__(self, balance):
                self.balance = balance
            def create_account(self):
                with open('password', 'a+') as file:
                    file.write(name + ':' + pwd + '\n')

            def deposit(self):
                amount = int(input("Enter the amount you want to deposit: "))

                if amount <= 0:
                    print("You must enter a positive amount.")
                    return

                self.balance += amount

                print("Deposit successful.")
                print("New balance:", self.balance)

                transaction = {
                    "Type": "Deposit",
                    "Amount": amount,
                    "Balance": self.balance,
                    "Time": tm.ctime()
                }

                with open("transactions.json", "r") as file:
                    transactions = json.load(file) # Reading a file

                transactions.append(transaction)

                with open("transactions.json", "w") as file:
                    json.dump(transactions, file, indent=4) # Writing into a file

            def withdraw(self):
                amount = int(input("Enter amount to withdraw: "))

                if amount > self.balance:
                    print("Insufficient funds.")
                    return

                self.balance -= amount

                print("Withdrawal successful.")
                print("New balance:", self.balance)

                transaction = {
                    "Type": "Withdraw",
                    "Amount": amount,
                    "Balance": self.balance,
                    "Time": tm.ctime()
                }

                with open("transactions.json", "r") as file:
                    transactions = json.load(file)

                transactions.append(transaction)

                with open("transactions.json", "w") as file:
                    json.dump(transactions, file, indent=4)
            def balance(self):
                 print(self.balance)

            def transfer(self):
                recipient = input("Recipient: ")
                amount = int(input("Amount: "))

                if amount > self.balance:
                    print("Insufficient funds.")
                    return

                self.balance -= amount

                print("Transfer successful.")

                transaction = {
                    "Type": "Transfer",
                    "Recipient": recipient,
                    "Amount": amount,
                    "Balance": self.balance,
                    "Time": tm.ctime()
                }

                with open("transactions.json", "r") as file:
                    transactions = json.load(file)

                transactions.append(transaction)

                with open("transactions.json", "w") as file:
                    json.dump(transactions, file, indent=4)
    class Customer(BankAccount):
            def validate_login(self):
                with open('password', 'r+') as file:
                    username = input('Enter your username: ')
                    password = input('Enter your password: ')
                    test = file.read()
                    found = False
                    Name,Pwd = test.strip().split(':')
                    for iteration in test:
                        if username == Name and password == Pwd:
                            found = True
                if found:
                    print('Login is successful')
                else:
                   print('Login is not successful')
    class Transaction(BankAccount):
        def transaction(self):
            with open("transactions.json", "r") as file:
                transactions = json.load(file)

            if not transactions:
                print("No transactions found.")
                return

            for transaction in transactions:
                print("----------------------")
                print("Type:", transaction["Type"])
                print("Amount:", transaction["Amount"])
                print("Balance:", transaction["Balance"])
                print("Time:", transaction["Time"])

                if transaction["Type"] == "Transfer":
                    print("Recipient:", transaction["Recipient"])
except (ValueError, TypeError, KeyError, FileExistsError, FileNotFoundError):
        print("Please enter a valid input")

try:
    balance = int(input('Enter your balance: '))
    customer = Customer(balance)
    transaction = Transaction(balance)
    customer.create_account()
    customer.validate_login()
    while True:
        option = int(input('Choose between the options above '))
        if option == 1:
            customer.create_account()
        elif option == 2:
            customer.validate_login()
        elif option == 3:
            customer.deposit()
        elif option == 4:
            customer.withdraw()
        elif option == 5:
            customer.transfer()
        elif option == 6:
            customer.balance()
        elif option == 7:
           transaction.transaction()
        elif option == 8:
            break

except (ValueError, TypeError, KeyError, FileExistsError, FileNotFoundError):
    print("Please enter a valid input")

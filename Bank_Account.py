
import random
import os

class BankAccount(object):
    def __init__(self, name, accountType, balance = 0):
                
        self.name = name
        self.accountType = accountType
        self.balance = balance

        self.accountNumber = random.randint(100000, 999999)        #Generate account id
        
        self.filename = str(self.accountNumber) + "_" + self.accountType + "_" + self.name + ".txt"     #Create file name as per step 3

               
        #  FORCE location to C:\pyth
        self.filepath = os.path.join(r"C:\pyth", self.filename)

        #print("Creating file at:", self.filepath)  

        #  Create file
        with open(self.filepath, "w") as file:
            file.write("Transaction History\n")
            file.write("-------------------\n")
        

        #base_path = os.path.dirname(__file__)
        #full_path = os.path.join(base_path, self.filename)

                #with open(self.filename, "w") as file:      #Creates the file with R/W access
            
         #   file.write("Transaction History\n")
         #   file.write("-------------------\n")
       
   
    
    #Deposit
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

            
            with open(self.filepath, "a") as file:      #Logs transaction to file
                file.write(f"Deposited: ${amount} | New Balance: ${self.balance}\n")

            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    #Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient funds. Cannot withdraw more than the balance.")
        else:
            self.balance -= amount

        # Log transaction to file
        with open(self.filepath, "a") as file:
            file.write(f"Withdrew: ${amount} | New Balance: ${self.balance}\n")

        print(f"Withdrew ${amount}. New balance: ${self.balance}") 

    #Retrieve account balance
    def get_balance(self):
        print(f"Current balance: ${self.balance}")
        return self.balance
    
    def get_account_id(self):
        return self.accountNumber

    def get_username(self):
        return self.name

    def get_account_type(self):
        return self.accountType
    
    
    def get_transaction_history(self):
        try:
            with open(self.filepath, "r") as file:
                history = file.read()
                return history
        except FileNotFoundError:
            return "No transaction history found."
        

#def menu():
# Create an account
name = input("Enter your name: ")
account_type = input("Enter account type (Checking/Savings): ")

account = BankAccount(name, account_type)

while True:
    print("\n--- Bank Menu ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. View Transaction History")
    print("5. Account Info")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)

    elif choice == "3":
        print(f"Current balance: ${account.get_balance()}")

    elif choice == "4":
        print("\nTransaction History:")
        print(account.get_transaction_history())

    elif choice == "5":
        print("\nAccount Info:")
        print(f"Name: {account.get_username()}")
        print(f"Account Type: {account.get_account_type()}")
        print(f"Account ID: {account.get_account_id()}")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
#menu()
         
       

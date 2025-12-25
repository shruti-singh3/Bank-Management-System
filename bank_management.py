
#BANK MANAGEMENT SYSTEM (MINI CONSOLE APP)

class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"✅ Rs.{amount} deposited successfully!")
        else:
            print("❌ Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:                                                       
            self.balance -= amount
            print(f"✅ Rs.{amount} withdrawn successfully!")
        else:
            print("❌ Insufficient balance or invalid amount.")

    def check_balance(self):
        print(f"💰 Current Balance: Rs.{self.balance}")

    def account_info(self):
        print("\n***** Account Information *****")
        print(f"Name: {self.name}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: Rs.{self.balance}")
        print("--------------------------------")

def main():
    print("🏦 Welcome to Mini Bank Management System 🏦")
    name = input("Enter Account Holder Name: ")
    acc_no = input("Enter Account Number: ")
    
    account = BankAccount(name, acc_no)

    while True:
        print("\n****** MENU ******")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Account Info")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            amount = float(input("Enter amount to deposit: "))
            account.deposit(amount)

        elif choice == '2':
            amount = float(input("Enter amount to withdraw: "))
            account.withdraw(amount)

        elif choice == '3':
            account.check_balance()

        elif choice == '4':
            account.account_info()

        elif choice == '5':
            print("🙏 Thank you for banking with us!")
            break

        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
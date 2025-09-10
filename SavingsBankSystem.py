import datetime
import time as tm

class Bank:
    def __init__(self):
        self.balance = 0
        self.records = []

    def show_time(self):
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    def deposit(self, amount):
        self.balance += amount
        print(f"\nDeposited ${amount:.2f} to Your A/C.\n")
        time = self.show_time()
        self.records.append(f"Deposited ${amount:.2f} to Account on {time}")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"\nWithdrew ${amount:.2f} from Your A/C.\n")
            time = self.show_time()
            self.records.append(f"Withdrew ${amount:.2f} from Your A/C on {time}")
        else:
            print("\nInsufficient Funds!!\n")
            time = self.show_time()
            self.records.append(f"Failed Attempt of Withdrew ${amount:.2f} from Your A/C on {time}")

    def check_balance(self):
        print(f"\nCurrent Balance in your Account is ${self.balance:.2f}.\n")
        time = self.show_time()
        self.records.append(f"Checked Balance on {time}")

    def view_statement(self):
        print("\n" + "=" * 50)
        if not self.records:
            print("No Transactions Yet.")
        else:
            print("                Transaction-Statement")
            for idx,record in enumerate(self.records, start=1):
                print(f"{idx}. {record}")
            print("=" * 50 + "\n")


def main():
    BK = Bank()

    print("-" * 50)
    print("Welcome to Python-Bank App")
    while True:
        print("1.Deposit")
        print("2.Withdraw")
        print("3.Check-Balance")
        print("4.View-Statement")
        print("5.Exit")

        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            amount = float(input("Enter Your Amount to Deposit: $"))
            print("Please Wait Your Request is Being Proceed..")
            tm.sleep(2)
            BK.deposit(amount)

        elif choice == 2:
            amount = float(input("Enter Your Amount to Withdraw: $"))
            print("Please Wait Your Request is Being Proceed..")
            tm.sleep(2)
            BK.withdraw(amount)

        elif choice == 3:
            print("Checking your Balance...")
            tm.sleep(2)
            BK.check_balance()
        
        elif choice == 4:
            print("Checking your Records...")
            tm.sleep(2)
            BK.view_statement()

        elif choice == 5:
            print("Exiting Bank-App. Have a Good Day!")
            break

        else:
            print("Invalid Choice! Please Try Again!!")

if __name__ == '__main__':
    main()
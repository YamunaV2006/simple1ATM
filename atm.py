class ATM:
    def __init__(self, balance=10000, pin=1234):
        self.balance = balance
        self.pin = pin

    def authenticate(self):
        entered_pin = int(input("Enter your PIN: "))
        if entered_pin == self.pin:
            print("Authentication successful.\n")
            return True
        else:
            print("Incorrect PIN. Access denied.\n")
            return False

    def check_balance(self):
        print(f"Your current balance is: ₹{self.balance}\n")

    def deposit(self):
        amount = float(input("Enter amount to deposit: ₹"))
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.\n")
        else:
            print("Invalid deposit amount.\n")

    def withdraw(self):
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("Invalid withdrawal amount.\n")
        elif amount > self.balance:
            print("Insufficient balance.\n")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.\n")

    def change_pin(self):
        new_pin = int(input("Enter new PIN: "))
        self.pin = new_pin
        print("PIN changed successfully.\n")


    def menu(self):
        while True:
            print("---- ATM MENU ----")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.\n")


# Main Program
atm = ATM()

if atm.authenticate():
    atm.menu()

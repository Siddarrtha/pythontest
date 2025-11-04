class BankAccount:
    def __init__(self, name, balance):
        self._name = name
        self._balance = balance
        self._is_active = True
        self._cheque_requested = False

    def check_balance(self):
        if not self._is_active:
            print("Account is frozen.")
        else:
            print("Account Holder:", self._balance)

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
        else:
            self._balance += amount
            print("Deposited", amount, self._balance)

    def request_cheque_book(self):
        if self._cheque_requested:
            print("Cheque book already requested.")
        else:
            self._cheque_requested = True
            print("Cheque book request approved.")

    def freeze_account(self):
        if not self._is_active:
            print("Account already frozen.")
        else:
            self._is_active = False
            print("Account frozen successfully.")

    def unfreeze_account(self):
        if self._is_active:
            print("Account already active.")
        else:
            self._is_active = True
            print("Account unfrozen successfully.")


class SavingsAccount(BankAccount):
    def __init__(self, name, balance, pin):
        super().__init__(name, balance)
        self.__pin = pin
        self._atm_requested = False
        self._daily_limit = 20000

    def __validate_pin(self, pin):
        return pin == self.__pin

    def check_balance(self, pin):
        if not self.__validate_pin(pin):
            print("Invalid PIN.")
        elif not self._is_active:
            print("Account is frozen.")
        else:
            print("Balance for", self._name,  self._balance)

    def withdraw(self, amount, pin):
        if not self.__validate_pin(pin):
            print("Invalid PIN.")
        elif not self._is_active:
            print("Account is frozen.")
        elif amount > self._balance:
            print("Insufficient funds.")
        elif amount > self._daily_limit:
            print("Exceeds daily withdrawal limit.")
        else:
            self._balance -= amount
            print("Withdrawn", amount, self._balance)

    def deposit(self, amount, pin):
        if not self.__validate_pin(pin):
            print("Invalid PIN.")
        elif amount <= 0:
            print("Invalid deposit amount.")
        else:
            self._balance += amount
            print("Deposited", amount, self._balance)

    def request_atm_card(self):
        if self._atm_requested:
            print("ATM card already requested.")
        else:
            self._atm_requested = True
            print("ATM card request approved.")


class BusinessAccount(BankAccount):
    def __init__(self, name, balance, overdraft_limit=50000, loan_limit=100000):
        super().__init__(name, balance)
        self._overdraft_limit = overdraft_limit
        self._loan_limit = loan_limit

    def withdraw(self, amount):
        if not self._is_active:
            print("Account is frozen.")
        elif amount > (self._balance + self._overdraft_limit):
            print("Withdrawal exceeds overdraft limit.")
        else:
            self._balance -= amount
            print("Withdrawn", amount, "Remaining balance:", self._balance)

    def request_loan(self, amount):
        if amount > self._loan_limit:
            print("Loan exceeds allowed limit.")
        else:
            print("Loan of", amount, "approved.")


def savings_account_menu(account):
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Request ATM Card")
        print("5. Request Cheque Book")
        print("6. Freeze Account")
        print("7. Unfreeze Account")
        print("8. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            pin = int(input("Enter PIN: "))
            account.check_balance(pin)
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            pin = int(input("Enter PIN: "))
            account.deposit(amount, pin)
        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            pin = int(input("Enter PIN: "))
            account.withdraw(amount, pin)
        elif choice == "4":
            account.request_atm_card()
        elif choice == "5":
            account.request_cheque_book()
        elif choice == "6":
            account.freeze_account()
        elif choice == "7":
            account.unfreeze_account()
        elif choice == "8":
            break
        else:
            print("Invalid choice.")


def business_account_menu(account):
    while True:
        print("\n1. Check Balance")
        print("2. Withdraw")
        print("3. Request Loan")
        print("4. Request Cheque Book")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            account.check_balance()
        elif choice == "2":
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)
        elif choice == "3":
            amount = float(input("Enter loan amount: "))
            account.request_loan(amount)
        elif choice == "4":
            account.request_cheque_book()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def main():
    print("1. Create Savings Account")
    print("2. Create Business Account")
    acc_type = input("Enter your choice: ")

    if acc_type == "1":
        name = input("Enter your name: ")
        balance = float(input("Enter initial balance: "))
        pin = int(input("Set your 4-digit PIN: "))
        account = SavingsAccount(name, balance, pin)
        savings_account_menu(account)
    elif acc_type == "2":
        name = input("Enter business name: ")
        balance = float(input("Enter initial balance: "))
        account = BusinessAccount(name, balance)
        business_account_menu(account)
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()


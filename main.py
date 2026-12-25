
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = True
        self.balance = balance
        self.is_active = is_active
        self._history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is closed")

        if value < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return BankAccount(
            f"{self.owner} & {other.owner}",
            self.balance + other.balance
        )

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    account = BankAccount("Ali", 5000)

    print(account)

    account.deposit(2000)
    account.withdraw(1000)

    print("Current balance:", account.balance)
    print("Transaction history:", account.history)
    print("Number of transactions:", len(account))

    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    try:
        account.deposit(-100)
    except ValueError as error:
        print("Error:", error)

    history_copy = account.history
    history_copy.append("Test transaction")

    print("Original history:", account.history)

    acc2 = BankAccount("Reza", 3000)

    print("Representation:", repr(account))
    print("Accounts are equal:", account == acc2)
    print("First account is greater:", account > acc2)

    acc3 = account + acc2
    print("Combined account:", acc3)

    account += 1000
    print("Balance after +=:", account.balance)

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)

    print("Float balance:", float(account))
    print("Account status:", bool(account))

    if account:
        print("Account is active")
    else:
        print("Account is inactive")


if __name__ == "__main__":
    main()

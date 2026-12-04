def sum_even(numbers: list) -> int:
    """Return the sum of all even integers in the list.
    Return 0 if the list is empty or has no even numbers.
    """
    total = 0

    for num in numbers:
        if num % 2 == 0:
            total += num
    return total


class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        # Store owner and initial balance
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self) -> float:
        """Return the current balance."""
        return self.balance

    def get_balance(self) -> float:
        """Return the current balance."""
        # TODO (Commit 3): Return balance
        pass

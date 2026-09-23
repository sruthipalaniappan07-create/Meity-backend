"""
SOLID Principles — Python Examples
-----------------------------------
S: Single Responsibility Principle
O: Open/Closed Principle
L: Liskov Substitution Principle
I: Interface Segregation Principle
D: Dependency Inversion Principle
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# S — Single Responsibility Principle
# A class should have only one reason to change.
# ---------------------------------------------------------------------------
class UserValidator:
    def validate(self, user):
        return bool(user.get("email"))


class UserRepository:
    def save(self, user):
        print(f"Saving user to database: {user}")


class EmailService:
    def send_welcome_email(self, user):
        print(f"Sending welcome email to {user['email']}")


# ---------------------------------------------------------------------------
# O — Open/Closed Principle
# Open for extension, closed for modification.
# ---------------------------------------------------------------------------
class Payment(ABC):
    @abstractmethod
    def execute(self, amount):
        ...


class CreditCardPayment(Payment):
    def execute(self, amount):
        print(f"Charging ${amount} to credit card")


class PaypalPayment(Payment):
    def execute(self, amount):
        print(f"Charging ${amount} via PayPal")


class PaymentProcessor:
    def process(self, payment: Payment, amount):
        payment.execute(amount)
        # Adding a new payment type = new Payment subclass,
        # no changes needed here.


# ---------------------------------------------------------------------------
# L — Liskov Substitution Principle
# Subclasses must be substitutable for their base class.
# ---------------------------------------------------------------------------
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    # Correct approach: Square models its own invariant instead of
    # silently overriding width/height setters, which would break
    # code that expects Rectangle's contract.
    def __init__(self, side):
        super().__init__(side, side)


# ---------------------------------------------------------------------------
# I — Interface Segregation Principle
# Prefer several small interfaces over one large one.
# ---------------------------------------------------------------------------
class Workable(ABC):
    @abstractmethod
    def work(self):
        ...


class Feedable(ABC):
    @abstractmethod
    def eat(self):
        ...


class HumanWorker(Workable, Feedable):
    def work(self):
        print("Working...")

    def eat(self):
        print("Eating lunch...")


class RobotWorker(Workable):
    # A robot only implements what it needs — no forced "eat" method
    def work(self):
        print("Working without breaks...")


# ---------------------------------------------------------------------------
# D — Dependency Inversion Principle
# Depend on abstractions, not concrete implementations.
# ---------------------------------------------------------------------------
class Database(ABC):
    @abstractmethod
    def save(self, record):
        ...


class MySQLDatabase(Database):
    def save(self, record):
        print(f"Saving {record} to MySQL")


class MongoDatabase(Database):
    def save(self, record):
        print(f"Saving {record} to MongoDB")


class OrderService:
    def __init__(self, database: Database):
        self.database = database  # any implementation can be injected

    def place_order(self, order):
        self.database.save(order)


if __name__ == "__main__":
    # SRP demo
    user = {"email": "test@example.com"}
    UserRepository().save(user)
    EmailService().send_welcome_email(user)

    # OCP demo
    PaymentProcessor().process(CreditCardPayment(), 100)

    # LSP demo
    print("Square area:", Square(4).area())

    # ISP demo
    RobotWorker().work()

    # DIP demo
    OrderService(MongoDatabase()).place_order({"item": "Book"})

"""Demonstrate library borrowing, error handling, and late fees."""

from models import Book, Member, Magazine, DVD


book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Python Magazine", 2, 45)
dvd = DVD("Python DVD", 3, 120)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)
# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. trigger the borrow-limit error and the not-borrowed error, catching each
try:
    alice.borrow(dvd)
    print("Alice borrowed:", dvd.describe())
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.borrow(dvd)  # Bob already has 1 item
except ValueError as e:
    print("Could not borrow:", e)

# 3. Polymorphism: one loop, no type checks
try:
    bob.borrow(book)  # Bob already has 1 item
except ValueError as e:
    print("Could not borrow:", e)

items = [book, magazine, dvd]  

for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
# 4. Class attribute shared by all objects

print("Total items created:", Book.total_items)

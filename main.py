# main.py
from models import Book, Magazine, DVD, Member 


book = Book("Python 101", 1, "A. Rao")

magazine = Magazine("Science Reporter", 2, "Scientist")

dvd = DVD("Software",5,"Paul")


alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. TODO: trigger the borrow-limit error and the not-borrowed error, catching each
try:
    bob.borrow(magazine)
    bob.borrow(dvd)
except ValueError as e:
    print("Couldnt borrrow:", e)    

try:
    bob.return_item(book)
except ValueError as e:
    print("Couldnt return:", e)

# 3. Polymorphism: one loop, no type checks

items = [book, magazine, dvd]  # TODO: add the magazine and the DVD
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
# 4. Class attribute shared by all objects
print("Total items created:", Book.total_items)

try:
    print(f"Checking book availability:{book.__available}")
except AttributeError as e:
    print("Cant access private attribute:", e)


print(f"Book Availability: {book.is_available()}")
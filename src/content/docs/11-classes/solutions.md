---
title: Unit 11 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 11.1 Predict the output

```text
old books 12
pillows 3
20
```

The first two lines show that `a` and `b` are independent instances with their own attributes.

In the last three lines, `c = a` does **not** create a new `Box`. Only calling `Box(...)` creates a new instance. `c` is an alias for the exact same `Box` object as `a` (just like list aliasing in Unit 06), so updating `c.weight = 20` changes `a.weight` too.

### 11.2 Predict the output

```text
off
on
None
off
```

The lamp starts off because `__init__` sets `self.on = False`. The first `lamp.switch()` flips it to `True`.

The third line is the trap: `print(lamp.switch())` calls `switch()`, which flips the lamp back to `False`, and then prints the return value of `switch()`. Because `switch()` has no `return` statement, it returns `None`. `self.on = not self.on` is a neat way to toggle a boolean between `True` and `False`.

### 11.3 Find the missing `self`

```python
class Greeter:
    def __init__(self, name):
        self.name = name

    def hello(self):
        return f"Hello, {self.name}!"

greeter = Greeter("Ada")
print(greeter.hello())   # Hello, Ada!
```

The one argument that Python passed is the `greeter` instance itself. Calling `greeter.hello()` is equivalent to `Greeter.hello(greeter)`, so Python automatically supplies `greeter` as the first argument. Because `def hello():` listed zero parameters, Python raised a `TypeError`. Every instance method needs `self` as its first parameter.

### 11.4 Find the missing `self`, part two

The first run raises `NameError: name 'celsius' is not defined` inside `fahrenheit()` because there is no local variable named `celsius` in that method. Changing it to `self.celsius` reveals the second error: `AttributeError: 'Thermometer' object has no attribute 'celsius'`.

```python
class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

thermometer = Thermometer(20)
print(thermometer.fahrenheit())   # 68.0
```

Inside `__init__`, writing `celsius = celsius` merely assigns the local parameter back to itself, and that local variable disappears as soon as `__init__` finishes. Only `self.celsius = celsius` stores the value as an attribute on the object. When you see an `AttributeError` on your own class, check `__init__` first.

### 11.5 The class or an instance?

`print(basket)` outputs:

```text
<class '__main__.Basket'>
```

Because `Basket` had no parentheses after it, `basket` holds the class itself rather than a `Basket` instance. When `basket.add("apple")` runs, there is no instance for Python to pass as `self`, so `"apple"` fills `self` and nothing is left for `item`, causing `TypeError: Basket.add() missing 1 required positional argument: 'item'`.

Adding `()` fixes it:

```python
class Basket:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

basket = Basket()
basket.add("apple")
print(basket.items)   # ['apple']
```

### 11.6 Match the error to the mistake

- **Program A -> Message 2:** `Song()` omits the required `title` argument. Fix with `Song("Yellow")`.
- **Program B -> Message 4:** `Song.show()` calls the method on the class with no instance to serve as `self`. Fix with `Song("Yellow").show()`.
- **Program C -> Message 3:** `titel` is a typo for `title`.
- **Program D -> Message 1:** `def show():` forgot `self`, while Python passed the `Song` instance anyway. Fix with `def show(self):`.

Here is a clean version with all four bugs fixed:

```python
class Song:
    def __init__(self, title):
        self.title = title

    def show(self):
        return self.title

song = Song("Yellow")
print(song.title)    # Yellow
print(song.show())   # Yellow
```

Notice the subtle difference between messages 1 and 4: message 1 (`takes 0 positional arguments but 1 was given`) means `self` is missing from the `def`, whereas message 4 (`missing 1 required positional argument: 'self'`) means you called the method on the class without an instance before the dot.

---

## Core

### 11.7 Rectangle

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

small = Rectangle(3, 4)
big = Rectangle(10, 10)

print(small.area(), small.perimeter())   # 12 14
print(big.area(), big.perimeter())       # 100 40
print(small.is_square())                 # False
print(big.is_square())                   # True
```

`is_square()` returns the result of `self.width == self.height` directly because `==` already evaluates to `True` or `False`.

### 11.8 Counter

```python
class Counter:
    def __init__(self, start=0):
        self.count = start

    def click(self):
        self.count += 1

    def reset(self):
        self.count = 0

    def value(self):
        return self.count

counter = Counter()
counter.click()
counter.click()
counter.click()
print(counter.value())     # 3

counter.reset()
print(counter.value())     # 0

print(Counter(10).value()) # 10
```

Notice that the attribute is named `count` while the method is named `value`. Never give an attribute and a method the same name on the same class, or `self.value = 0` will overwrite the method with an integer.

Here is the two-counter sentence program:

```python
vowels = Counter()
others = Counter()

sentence = input("Sentence: ")
for character in sentence.lower():
    if character == " ":
        continue
    if character in "aeiou":
        vowels.click()
    else:
        others.click()

print(f"Vowels: {vowels.value()}")
print(f"Other letters: {others.value()}")
```

For `"Hello World"`, this prints `Vowels: 3` and `Other letters: 7`. If you want to skip punctuation as well as spaces, replace `if character == " ":` with `if not character.isalpha():`.

### 11.9 Dog years

First version:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def human_years(self):
        return self.age * 7

dogs = [Dog("Rex", 3), Dog("Fido", 7), Dog("Bella", 1)]

for dog in dogs:
    print(f"{dog.name} is {dog.age}, which is {dog.human_years()} in human years")
```

Updated `human_years()` method (the rest of the program stays identical):

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def human_years(self):
        if self.age <= 2:
            return self.age * 10.5
        return 21 + (self.age - 2) * 4

dogs = [Dog("Rex", 3), Dog("Fido", 7), Dog("Bella", 1)]

for dog in dogs:
    print(f"{dog.name} is {dog.age}, which is {dog.human_years()} in human years")
```

Output with the updated rule:

```text
Rex is 3, which is 25 in human years
Fido is 7, which is 41 in human years
Bella is 1, which is 10.5 in human years
```

Keeping the calculation inside `human_years()` means the code that uses `Dog` objects does not care how the formula works and never needs to change when the formula improves.

### 11.10 Bank account

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("A deposit must be more than zero")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("A withdrawal must be more than zero")
        if amount > self.balance:
            raise ValueError(f"Not enough money, the balance is {self.balance}")
        self.balance -= amount

    def get_balance(self):
        return self.balance


account = BankAccount("Ada")

while True:
    print()
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show balance")
    print("4. Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        try:
            amount = int(input("Amount to deposit: "))
            account.deposit(amount)
            print("Done")
        except ValueError as error:
            print(f"Problem: {error}")

    elif choice == "2":
        try:
            amount = int(input("Amount to withdraw: "))
            account.withdraw(amount)
            print("Done")
        except ValueError as error:
            print(f"Problem: {error}")

    elif choice == "3":
        print(f"Balance: {account.get_balance()}")

    elif choice == "4":
        print("Bye")
        break

    else:
        print("I did not understand that choice")
```

Both `int("abc")` and a rejected `deposit()`/`withdraw()` raise `ValueError`, so the single `except ValueError as error:` catches either mistake. Keeping `print()` out of `BankAccount` and raising exceptions instead lets the menu handle user messages while keeping the class reusable in non-interactive programs.

### 11.11 Student with marks

```python
class Student:
    def __init__(self, name):
        self.name = name
        self.marks = []

    def add_mark(self, mark):
        if mark < 0 or mark > 100:
            raise ValueError(f"A mark must be from 0 to 100, not {mark}")
        self.marks.append(mark)

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def best(self):
        if not self.marks:
            return None
        return max(self.marks)


ada = Student("Ada")
grace = Student("Grace")
alan = Student("Alan")

for mark in [88, 92, 79]:
    ada.add_mark(mark)
for mark in [95, 90]:
    grace.add_mark(mark)
alan.add_mark(71)

try:
    alan.add_mark(150)
except ValueError as error:
    print(error)

students = [ada, grace, alan]

for student in students:
    print(f"{student.name}: {student.average():.1f}, best {student.best()}")

top = students[0]
for student in students:
    if student.average() > top.average():
        top = student
print(f"Highest average: {top.name}")

print(Student("Linus").average(), Student("Linus").best())
```

Output:

```text
A mark must be from 0 to 100, not 150
Ada: 86.3, best 92
Grace: 92.5, best 95
Alan: 71.0, best 71
Highest average: Grace
0 None
```

Returning `0` for `average()` and `None` for `best()` when `self.marks` is empty prevents an unplanned `ZeroDivisionError` or `ValueError` from `max()`. Raising a clear `ValueError` on an empty list would also be a reasonable design as long as you choose it intentionally.

### 11.12 Readable printing

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Rectangle {self.width} by {self.height}"


class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} years old"


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __str__(self):
        return f"{self.owner} has {self.balance}"


box = Rectangle(3, 4)
rex = Dog("Rex", 3)
account = BankAccount("Ada", 150)

print(box)
print(rex)
print(account)
print(f"My dog is {rex}")

things = [box, rex, account]
print(things)

for thing in things:
    print(thing)
```

Passing the whole list to `print(things)` prints the raw `<__main__.Rectangle object at 0x...>` strings because Python's `list` uses `__repr__` rather than `__str__` for its elements. Iterating over the list and calling `print(thing)` on each item calls `__str__` and prints the readable form.

### 11.13 A shelf of books

```python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"


def find_by_author(books, author):
    found = []
    for book in books:
        if book.author.lower() == author.lower():
            found.append(book)
    return found


def oldest(books):
    if not books:
        return None
    result = books[0]
    for book in books:
        if book.year < result.year:
            result = book
    return result


books = [
    Book("Dune", "Frank Herbert", 1965),
    Book("Emma", "Jane Austen", 1815),
    Book("Persuasion", "Jane Austen", 1817),
    Book("Frankenstein", "Mary Shelley", 1818),
    Book("Children of Dune", "Frank Herbert", 1976),
]

author = input("Author: ").strip()
matches = find_by_author(books, author)

if matches:
    for book in matches:
        print(book)
else:
    print("No books by that author")

print(f"Oldest: {oldest(books)}")
```

`find_by_author()` and `oldest()` live outside `Book` because they answer questions about a collection of books rather than a single book. Both sides of the author comparison call `.lower()` so `"jane austen"` matches `"Jane Austen"`.

### 11.14 Transfer between accounts

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("A deposit must be more than zero")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("A withdrawal must be more than zero")
        if amount > self.balance:
            raise ValueError(f"Not enough money, the balance is {self.balance}")
        self.balance -= amount

    def get_balance(self):
        return self.balance

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)


ada = BankAccount("Ada", 100)
grace = BankAccount("Grace")

ada.transfer(grace, 30)
print(ada.get_balance(), grace.get_balance())   # 70 30

try:
    ada.transfer(grace, 500)
except ValueError as error:
    print(f"Transfer refused: {error}")

print(ada.get_balance(), grace.get_balance())   # 70 30
```

The order matters a great deal. `self.withdraw(amount)` must come first: if the withdrawal fails and raises `ValueError`, `transfer()` stops immediately before `other.deposit(amount)` runs, so neither balance changes. If you deposited first and the withdrawal then failed, Grace would end up with money that never left Ada's account.

Delegating to `withdraw()` and `deposit()` also reuses all existing validation rules automatically.

---

## Stretch

### 11.15 Shopping cart

```python
class Item:
    def __init__(self, name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def remove(self, name):
        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                return
        raise ValueError(f"There is no {name} in the cart")

    def total(self):
        result = 0
        for item in self.items:
            result += item.total()
        return result

    def most_expensive(self):
        if not self.items:
            return None
        best = self.items[0]
        for item in self.items:
            if item.total() > best.total():
                best = item
        return best

    def receipt(self):
        for item in self.items:
            print(f"{item.quantity} x {item.name} at {item.price} = {item.total()}")
        print(f"Total: {self.total()}")


cart = ShoppingCart()
cart.add(Item("bread", 3, 2))
cart.add(Item("cheese", 8))
cart.add(Item("apples", 1, 6))
cart.receipt()

print()
print(f"Most expensive: {cart.most_expensive().name}")

cart.remove("apples")
cart.receipt()

try:
    cart.remove("milk")
except ValueError as error:
    print(error)

print(ShoppingCart().most_expensive())
```

Both `Item` and `ShoppingCart` have a `total()` method, and there is no conflict because Python looks up the method on whichever object sits before the dot. In `remove()`, the `return` right after `self.items.remove(item)` exits the method as soon as the matching item is deleted, so the `raise ValueError` line only runs if the entire loop finishes without finding a match.

### 11.16 A grade book as a class

```python
class GradeBook:
    def __init__(self):
        self.scores = {}

    def add(self, name, score):
        if score < 0 or score > 100:
            raise ValueError(f"A score must be from 0 to 100, not {score}")
        self.scores[name] = score

    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores.values()) / len(self.scores)

    def best(self):
        if not self.scores:
            return None, None
        top_name = None
        top_score = -1
        for name, score in self.scores.items():
            if score > top_score:
                top_name = name
                top_score = score
        return top_name, top_score

    def report(self):
        for name in sorted(self.scores):
            print(f"{name}: {self.scores[name]}")
        print(f"Average: {self.average():.1f}")
        if self.scores:
            name, score = self.best()
            print(f"Best: {name} with {score}")


book = GradeBook()

while True:
    name = input("Name (empty to finish): ").strip().title()
    if not name:
        break
    while True:
        try:
            score = int(input(f"Score for {name}: "))
            book.add(name, score)
            break
        except ValueError as error:
            print(f"Problem: {error}")

book.report()
```

This combines a dictionary and a class cleanly: the dictionary handles fast name-to-score lookups (and automatically overwrites an older score when the same name is entered twice), while `GradeBook` wraps that dictionary with range validation and reporting methods. Because the main loop only calls `book.add()` and `book.report()`, you could later change `GradeBook`'s internal storage without touching the main loop.

### 11.17 Saving objects to JSON

The initial snippet prints `Object of type Book is not JSON serializable`. "Serializable" means able to be converted into a plain text format like JSON, which only supports dictionaries, lists, strings, numbers, booleans, and `None`.

```python
import json


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def to_dict(self):
        return {"title": self.title, "author": self.author, "year": self.year}

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"


def save_books(books, filename):
    data = []
    for book in books:
        data.append(book.to_dict())
    with open(filename, "w") as file:
        json.dump(data, file, indent=2)


def load_books(filename):
    try:
        with open(filename) as file:
            data = json.load(file)
    except FileNotFoundError:
        return []

    books = []
    for item in data:
        books.append(Book(item["title"], item["author"], item["year"]))
    return books


books = [
    Book("Dune", "Frank Herbert", 1965),
    Book("Emma", "Jane Austen", 1815),
    Book("Frankenstein", "Mary Shelley", 1818),
]

save_books(books, "books.json")
loaded = load_books("books.json")

for book in loaded:
    print(book)

print(load_books("no_such_file.json"))
```

On the way out, `to_dict()` converts each `Book` into a plain dictionary that `json.dump()` understands. On the way back in, `load_books()` reads those dictionaries and instantiates fresh `Book` objects with the same attributes.

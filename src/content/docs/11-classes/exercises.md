---
title: Unit 11 exercises
sidebar:
  label: Exercises
  order: 2
---

Every class design starts with two questions: what data does this object hold, and what actions can it perform? Write `__init__` first, instantiate one object, and print its attributes. Only add methods once that works.

---

## Warm-ups

### 11.1 Predict the output

```python
class Box:
    def __init__(self, label, weight):
        self.label = label
        self.weight = weight

a = Box("books", 12)
b = Box("pillows", 2)
b.weight = 3
a.label = "old books"
print(a.label, a.weight)
print(b.label, b.weight)

c = a
c.weight = 20
print(a.weight)
```

Predict what each line prints before running it. In the last three lines, is `c` a new `Box` instance?

### 11.2 Predict the output

```python
class Lamp:
    def __init__(self):
        self.on = False

    def switch(self):
        self.on = not self.on

    def status(self):
        if self.on:
            return "on"
        return "off"

lamp = Lamp()
print(lamp.status())
lamp.switch()
print(lamp.status())
print(lamp.switch())
print(lamp.status())
```

Notice that `__init__` takes only `self` here, so every `Lamp` starts turned off. Predict all four lines of output.

### 11.3 Find the missing `self`

This program is meant to print `Hello, Ada!`, but it crashes:

```python
class Greeter:
    def __init__(self, name):
        self.name = name

    def hello():
        return f"Hello, {self.name}!"

greeter = Greeter("Ada")
print(greeter.hello())
```

```text
TypeError: Greeter.hello() takes 0 positional arguments but 1 was given
```

The call `greeter.hello()` has nothing inside the parentheses. What is the one argument that Python says was given? Fix the bug.

### 11.4 Find the missing `self`, part two

This program is meant to print `68.0`. There are two separate mistakes, and fixing the first one reveals the second:

```python
class Thermometer:
    def __init__(self, celsius):
        celsius = celsius

    def fahrenheit(self):
        return celsius * 9 / 5 + 32

thermometer = Thermometer(20)
print(thermometer.fahrenheit())
```

Run it, read the error, fix that line, and run it again. Then explain why `celsius = celsius` inside `__init__` does nothing useful.

### 11.5 The class or an instance?

```python
class Basket:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

basket = Basket
print(basket)
basket.add("apple")
```

Before running this, predict what `print(basket)` displays. Then run it and read the error on the last line. The error says an argument is missing even though `"apple"` is right there. Where did `"apple"` go, and how do you fix the bug with two characters?

### 11.6 Match the error to the mistake

Match each of the four programs below to its exact error message before running anything. Then run them to verify and fix each one.

Program A:

```python
class Song:
    def __init__(self, title):
        self.title = title

song = Song()
```

Program B:

```python
class Song:
    def __init__(self, title):
        self.title = title

    def show(self):
        return self.title

print(Song.show())
```

Program C:

```python
class Song:
    def __init__(self, title):
        self.title = title

song = Song("Yellow")
print(song.titel)
```

Program D:

```python
class Song:
    def __init__(self, title):
        self.title = title

    def show():
        return "a song"

print(Song("Yellow").show())
```

Error messages:

1. `TypeError: Song.show() takes 0 positional arguments but 1 was given`
2. `TypeError: Song.__init__() missing 1 required positional argument: 'title'`
3. `AttributeError: 'Song' object has no attribute 'titel'. Did you mean: 'title'?`
4. `TypeError: Song.show() missing 1 required positional argument: 'self'`

---

## Core

### 11.7 Rectangle

Write a `Rectangle` class whose `__init__` takes `width` and `height` and stores them as attributes. Add two methods that return numbers: `area()` and `perimeter()` (which is `2 * (width + height)`).

Instantiate two rectangles of different sizes and print each one's area and perimeter.

Then add an `is_square()` method that returns a boolean (`True` or `False`, not a string).

### 11.8 Counter

Write a `Counter` class for counting events, such as people entering a room:

- `__init__` starts the count at `0`.
- `click()` adds `1` to the count.
- `reset()` sets the count back to `0`.
- `value()` returns the current count.

Test it by clicking three times, printing the value, resetting, and printing again.

Next, update `__init__` so it accepts a starting number with a default value of `0`, so `Counter()` starts at `0` and `Counter(10)` starts at `10`.

Finally, use two `Counter` instances in one program: ask the user for a sentence, iterate over its characters (ignoring spaces), click one counter for each vowel and the other for every other character, and print both counts at the end.

### 11.9 Dog years

Write a `Dog` class with `name` and `age` attributes, plus a `human_years()` method that returns `age * 7`.

Create three dogs, put them in a list, and print a line like this for each one:

```text
Rex is 3, which is 21 in human years
```

Now update `human_years()` to use a more realistic rule: each of the first two years counts as `10.5` human years, and every year after that counts as `4` (so age 1 is `10.5`, age 2 is `21`, and age 3 is `25`). Notice that only the method changes while the printing loop stays untouched.

### 11.10 Bank account

Write a `BankAccount` class with an `owner` and a `balance` (defaulting to `0`):

- `deposit(amount)` adds to the balance, raising `ValueError` if `amount <= 0`.
- `withdraw(amount)` subtracts from the balance, raising `ValueError` if `amount <= 0` or if `amount > self.balance`.
- `get_balance()` returns the current balance.

Build a small menu around one account inside a `while True` loop:

```text
1. Deposit
2. Withdraw
3. Show balance
4. Quit
```

Read amounts with `int(input(...))` and wrap each deposit and withdrawal in `try`/`except ValueError as error` to print the error message. Try typing a word like `abc` instead of a number and notice that `int("abc")` raises `ValueError` too, so the same `except` block catches it.

### 11.11 Student with marks

Write a `Student` class with a `name` and a `marks` list that starts empty:

- `add_mark(mark)` appends a mark, raising `ValueError` if `mark` is below `0` or above `100`.
- `average()` returns the average of the marks.
- `best()` returns the highest mark.

Decide deliberately what `average()` and `best()` should return when there are no marks yet so your class does not crash unexpectedly.

Create three students, give each one some marks, print each name with its average to one decimal place, and print the student with the highest average at the end.

### 11.12 Readable printing

Add a `__str__` method to your `Rectangle` (from 11.7), `Dog` (from 11.9), and `BankAccount` (from 11.10) so printing them produces output like:

```text
Rectangle 3 by 4
Rex, 3 years old
Ada has 150
```

Print each instance directly with `print()` and inside an f-string.

Then place all three instances into a list and pass that list to `print()`. What do you see, and how should you print them to get the readable form for each one?

### 11.13 A shelf of books

Write a `Book` class with `title`, `author`, and `year`, and a `__str__` method returning text like `Dune by Frank Herbert (1965)`.

Create a list of at least five books. Then write two regular functions outside the class (because they operate on a collection of books rather than a single book):

- `find_by_author(books, author)` returns a list of books by that author, ignoring letter case.
- `oldest(books)` returns the book with the smallest year.

Ask the user for an author, print every matching book (or `No books by that author`), and print the oldest book.

### 11.14 Transfer between accounts

Add a `transfer(self, other, amount)` method to your `BankAccount` from 11.10 that moves `amount` from `self` to `other` (another `BankAccount` instance).

Call `self.withdraw()` and `other.deposit()` inside `transfer()` instead of modifying `balance` directly. Verify that when there is not enough money, `transfer()` raises `ValueError` and neither account's balance changes:

```python
ada = BankAccount("Ada", 100)
grace = BankAccount("Grace")
ada.transfer(grace, 30)
print(ada.get_balance(), grace.get_balance())   # should be 70 30
```

Think carefully about the order of operations: does it matter whether `transfer()` calls `withdraw()` first or `deposit()` first?

---

## Stretch

### 11.15 Shopping cart

Write two classes that collaborate:

`Item` has `name`, `price` (whole numbers), and `quantity` (defaulting to `1`), plus a `total()` method that returns `price * quantity`.

`ShoppingCart` holds a list of `Item` objects that starts empty:

- `add(item)` adds an `Item` to the cart.
- `remove(name)` removes the item with that name, raising `ValueError` if no such item is in the cart.
- `total()` returns the combined total of all items.
- `most_expensive()` returns the `Item` with the largest `total()`, or `None` if the cart is empty.
- `receipt()` prints one line per item and the final total:

```text
2 x bread at 3 = 6
1 x cheese at 8 = 8
Total: 14
```

Notice that `ShoppingCart.total()` can delegate the per-item calculation to each `item.total()`.

### 11.16 A grade book as a class

Write a `GradeBook` class that wraps a dictionary mapping student names to scores:

- `add(name, score)` stores a score (replacing any earlier score for the same name) and raises `ValueError` if the score is outside `0` to `100`.
- `average()` returns the average score, or `0` if empty.
- `best()` returns `(name, score)` for the top student, or `(None, None)` if empty.
- `report()` prints every student and score sorted alphabetically by name, followed by the average and the best student.

Write a main loop that asks for names and scores until the user enters an empty name, prints an error and re-prompts on invalid scores, and prints the report at the end. Notice that the main program never touches the underlying dictionary directly.

### 11.17 Saving objects to JSON

The `json` module from Unit 09 knows how to serialize lists and dictionaries, but not custom classes. Run this snippet to see the error:

```python
import json

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

book = Book("Dune", "Frank Herbert", 1965)
try:
    print(json.dumps(book))
except TypeError as error:
    print(error)
```

To save and load objects with JSON, convert each object to a dictionary before saving and reconstruct each object from its dictionary after loading:

1. Add a `to_dict()` method to `Book` that returns `{"title": ..., "author": ..., "year": ...}`.
2. Write `save_books(books, filename)` to build a list of dictionaries and save it with `json.dump()`.
3. Write `load_books(filename)` to load the JSON list and build a `Book` instance from each dictionary, returning an empty list if the file does not exist.

Save three books, load them back into a new list, and print each loaded book to verify they round-tripped properly.

---

## Check yourself

Try to do these without looking at your notes:

- Write a class with `__init__` and two methods, and instantiate two independent objects from it.
- Explain what `self` is and how Python supplies its value when you call a method.
- Explain the difference between `Dog` and `Dog("Rex", 3)`.
- Diagnose a `TypeError` that counts one more argument than you typed.
- Add `__str__` to a class so `print()` outputs readable text.
- Decide intentionally whether a dictionary or a class is a better fit for a given problem.

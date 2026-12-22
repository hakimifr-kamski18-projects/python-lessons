---
title: Unit 11 — Classes
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`first_class.py`](/code/11-classes/first_class.py), [`methods.py`](/code/11-classes/methods.py), [`objects_in_a_list.py`](/code/11-classes/objects_in_a_list.py), [`bank_account.py`](/code/11-classes/bank_account.py)

**Prerequisites:** Units 00 to 10, especially Unit 05 (`raise`, `try`, and `except`), Unit 07 (functions, parameters, `return`, and scope), and Unit 08 (dictionaries and lists of dictionaries).

Suppose you are tracking students and their test scores using tools you already know: a list of dictionaries and a couple of helper functions.

```python
students = [
    {"name": "Ada", "scores": [88, 92]},
    {"name": "Grace", "scores": [95, 98]},
]

def add_score(student, score):
    student["scores"].append(score)

def average(student):
    return sum(student["scores"]) / len(student["scores"])

add_score(students[0], 79)

for student in students:
    print(f"{student['name']}: {average(student):.1f}")
```

That works, and for tiny scripts it is completely fine. As a program grows, though, a few cracks start to show. Every helper function takes a `student` dictionary as its first parameter, yet nothing in the code ties those functions to that dictionary shape. A typo in a string key like `student["socres"]` only blows up when that exact line executes. Most importantly, the data and the operations that belong to it live in separate places, leaving you to remember which functions work with which dictionaries.

A **class** solves this by bundling data and the functions that operate on that data into a single custom type.

## 1. Why classes exist

You have actually been working with classes since the start of the course. Run these two lines:

```python
print(type("hello"))   # <class 'str'>
print(type([1, 2]))    # <class 'list'>
```

A string is a type of value that comes with its own **methods** (functions attached to an object, called with a dot) such as `.upper()`, `.strip()`, and `.split()`. A list is another type, with `.append()` and `.sort()`. Someone defined those classes once, and every string and list you create gets all of those methods automatically.

Writing your own **class** lets you define a new type of value with its own data and its own methods. You have been calling methods since Unit 02, and now you are going to write the types they live on.

## 2. Your first class

Open [`first_class.py`](/code/11-classes/first_class.py) to try this directly.

```python
class Dog:
    pass

rex = Dog()
fido = Dog()

print(type(rex))
print(rex)
print(fido)
```

A class definition starts with the `class` keyword, a name, a colon, and an indented body (`pass` is a placeholder that does nothing).

There are three details to notice right away:

- **Class names use CapWords (PascalCase)**, starting with a capital letter for each word (`Dog`, `BankAccount`, `ShoppingCart`). Functions and variables stay `lowercase_with_underscores`. Python does not enforce this convention, but everyone follows it so you can tell a class from a function at a glance.
- **Calling a class with parentheses instantiates it**, creating a brand-new **object** (also called an **instance** of that class). `Dog()` works like a factory that returns a separate `Dog` object each time you call it, so `rex` and `fido` are two distinct objects.
- **The default printout looks cryptic**, showing something like `<__main__.Dog object at 0x...>`. `__main__` is the file you ran, and the hex number is the object's memory address. Notice that `rex` and `fido` have different addresses because they are two separate objects.

A helpful mental model is a blueprint and houses. The class (`Dog`) is the blueprint, and each instance (`rex`, `fido`) is a house built from it. You can build as many houses as you want from one blueprint, and painting one house does not paint any of the others.

You *can* attach variables directly to an object from outside, though real code rarely does this:

```python
class Dog:
    pass

rex = Dog()
fido = Dog()
rex.name = "Rex"
fido.name = "Fido"
print(rex.name)
print(fido.name)
```

Here `rex.name` is an **attribute** (a variable stored on an object, accessed with a dot). If you create a third dog and try to print its `name` without setting it first, Python raises `AttributeError: 'Dog' object has no attribute 'name'`. Relying on callers to set attributes manually makes it far too easy to forget one. That is what `__init__` fixes.

## 3. `__init__` and `self`

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

rex = Dog("Rex", 3)
fido = Dog("Fido", 7)

print(rex.name, rex.age)
print(fido.name, fido.age)
```

`__init__` (short for "initialize", with two underscores on each side) is a special method that Python runs automatically every time you instantiate a class.

Trace what happens step by step when `rex = Dog("Rex", 3)` runs:

1. Python allocates a new, empty `Dog` object.
2. Python calls `__init__`, automatically passing that new object as the first argument (`self`), `"Rex"` as `name`, and `3` as `age`.
3. `self.name = name` stores `"Rex"` as an attribute on the new object, and `self.age = age` stores `3`.
4. `__init__` finishes, and `Dog("Rex", 3)` returns the initialized object, which gets assigned to `rex`.

Inside the class definition, you do not know which variable name the caller will use (`rex`, `fido`, or an element in a list), so Python refers to the current object as `self`. When `fido = Dog("Fido", 7)` runs, the exact same `__init__` code runs again, only this time `self` refers to the new Fido object.

Notice that the two `name`s in `self.name = name` are different things. The `name` on the right is a local parameter that disappears when `__init__` returns. The `self.name` on the left is an attribute that stays attached to the object for as long as the object exists. To convince yourself, try renaming the parameter to `dog_name`:

```python
class Dog:
    def __init__(self, dog_name, age):
        self.name = dog_name
        self.age = age

rex = Dog("Rex", 3)
print(rex.name)
```

That works identically. Matching the parameter name and the attribute name is just a convenient convention. Similarly, `self` is not a reserved keyword in Python, just a universal convention that you should always follow.

Once an object is created, you can read and modify its attributes with a dot, and changing one instance leaves all other instances untouched:

```python
rex.age = 4
print(rex.age, fido.age)   # 4 7
```

## 4. Writing methods

Open [`methods.py`](/code/11-classes/methods.py) to run and modify this example.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.tricks = []

    def describe(self):
        return f"{self.name} is {self.age} years old"

    def have_birthday(self):
        self.age += 1

    def add_trick(self, trick):
        self.tricks.append(trick)

rex = Dog("Rex", 3)
print(rex.describe())
rex.have_birthday()
print(rex.describe())
rex.add_trick("sit")
print(rex.tricks)
```

A **method** is simply a function defined inside a class. It follows all the function rules from Unit 07, plus two rules specific to classes:

1. Its first parameter is always `self`.
2. Inside the method, you access the object's attributes and other methods through `self` (such as `self.name` or `self.age`).

When you call a method like `rex.add_trick("sit")`, you do not pass `self` yourself. Python passes the object before the dot as `self` automatically.

### Where `self` actually comes from

Run both of these lines and compare their output:

```python
print(rex.describe())
print(Dog.describe(rex))
```

They print the exact same string. When you write `rex.describe()`, Python translates that into `Dog.describe(rex)`, placing `rex` into the `self` parameter. The built-in methods you have been calling since Unit 02 work the exact same way:

```python
print("ada".upper())
print(str.upper("ada"))
```

### Methods that return values vs. methods that mutate

Just like functions and list methods, methods generally fall into two categories:

- Methods like `describe()` compute and **return** a value without changing the object.
- Methods like `have_birthday()` and `add_trick()` **mutate** the object in place and return `None`.

If you write `print(rex.have_birthday())`, Python increments `rex.age` and then prints `None` because `have_birthday()` has no `return` statement. That is the exact same behaviour you saw with `print(items.append(4))` in Unit 06.

Also notice that `self.tricks = []` is created inside `__init__`. That ensures every `Dog` gets its own independent list. Never put a mutable list like `tricks = []` directly in the class body outside `__init__`, or every instance would share the same list (the aliasing trap from Unit 06). Setting all attributes inside `__init__` with `self.` avoids that completely.

## 5. Common mistakes and how to read their errors

Seeing the most common class errors once makes them easy to recognize when they happen in your own code. A single rule explains half of them: **if a `TypeError` reports one more argument than you typed, the extra argument is `self`.**

- **Forgetting `self` in a method definition:**
  ```python
  class Cat:
      def speak():
          return "Meow"

  print(Cat().speak())
  # TypeError: Cat.speak() takes 0 positional arguments but 1 was given
  ```
  You wrote empty parentheses, yet Python passed the `Cat` instance as `self`, and `speak()` had no parameter to receive it.
- **Forgetting `self.` before an attribute:**
  ```python
  class Cat:
      def __init__(self, name):
          self.name = name

      def shout(self):
          return name.upper()
  # NameError: name 'name' is not defined
  ```
  Without `self.`, Python looks for a local variable called `name`, which does not exist inside `shout()`. If you forget `self.` inside `__init__` (writing `name = name`), `__init__` runs silently and you get an `AttributeError` later when another method tries to read `self.name`.
- **Forgetting parentheses when instantiating a class:**
  `account = BankAccount` stores the class itself (the blueprint) rather than a new instance. Calling `account.deposit(50)` then fails with `missing 1 required positional argument: 'amount'` because `50` landed in `self`!
- **Calling an instance method on the class itself:**
  `Dog.describe()` raises `missing 1 required positional argument: 'self'` because there is no `Dog` instance before the dot.
- **Wrong number of arguments to `__init__`:**
  `Dog("Rex")` gives `missing 1 required positional argument: 'age'`, while `Dog("Rex", 3, 4)` says `takes 3 positional arguments but 4 were given` (counting `self` plus the three values you passed).
- **Misspelling `__init__`** (for example `_init_` with single underscores):
  Python ignores your misspelled method and raises `TypeError: Dog() takes no arguments`.
- **Forgetting parentheses on a method call:**
  `print(rex.describe)` does not crash; it prints `<bound method Dog.describe of ...>` instead of calling the method.

## 6. Working with many objects

Open [`objects_in_a_list.py`](/code/11-classes/objects_in_a_list.py). Here is the student example from the start of the unit rewritten as a class:

```python
class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def report(self):
        return f"{self.name}: {self.average():.1f}"

students = [Student("Ada"), Student("Grace"), Student("Alan")]
students[0].add_score(88)
students[0].add_score(92)
students[1].add_score(95)
students[2].add_score(71)

for student in students:
    print(student.report())
```

Notice that `report()` calls `self.average()`. A method can call another method on the same object through `self`, just like it reads attributes through `self`.

A list of objects behaves like any other list, so all your loop patterns from earlier units still apply. Here is the "largest so far" pattern and a search function:

```python
best = students[0]
for student in students:
    if student.average() > best.average():
        best = student
print(best.name)
```

```python
def find_student(students, name):
    for student in students:
        if student.name == name:
            return student
    return None
```

Keep in mind that `best` and whatever `find_student()` returns are not copies. They are references (aliases) to the exact same `Student` objects living inside the `students` list, so calling `best.add_score(100)` updates that student inside the list as well.

## 7. Customizing `print()` with `__str__`

Right now, `print(rex)` displays `<__main__.Dog object at 0x...>`. To give your class a clean, human-readable text representation, define a `__str__` method:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age})"

rex = Dog("Rex", 3)
print(rex)                 # Rex (3)
print(f"My dog is {rex}")  # My dog is Rex (3)
```

You never call `__str__()` directly. `print()`, `str()`, and f-strings invoke it for you automatically.

The one rule for `__str__` is that it must **return** a string, never call `print()` itself. If you print inside `__str__` and forget to return a string, Python prints your text and then crashes with `TypeError: __str__ returned non-string (type NoneType)`.

One small surprise: printing a whole list of objects (`print(students)`) still displays the raw `<__main__.Student object at ...>` form for each item, because lists use a different special method (`__repr__`) when displaying their elements. To print a list of objects nicely, iterate over the list and print each object individually.

## 8. Class or dictionary?

Because both classes and dictionaries can hold named pieces of data, it is natural to wonder when to use which.

- **Use a dictionary** when your data is a lookup table whose keys are dynamic or not fixed ahead of time (word counts, phone books, configuration settings), or when the data goes straight to and from JSON.
- **Use a class** when you are modeling a distinct kind of thing with a fixed set of attributes and actions that belong to it (a `Student`, a `BankAccount`, a `Book`). A strong signal is noticing several functions that all accept the same dictionary shape as their first parameter.
- **Use a class when you have rules to protect.** With a dictionary, any line of code can set `account["balance"] = -500`. With a class, updates go through methods like `withdraw()`, keeping the validation rules in one place.

In real programs, you often combine both: an object can hold a list or dictionary as an attribute, and a dictionary can map names to objects. When you are unsure, starting with a dictionary and refactoring to a class once helper functions start piling up is completely normal.

## 9. Putting it together

Open [`bank_account.py`](/code/11-classes/bank_account.py) to run the full version of this example.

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

    def __str__(self):
        return f"{self.owner} has {self.balance}"

account = BankAccount("Ada", 100)
account.deposit(50)
print(account)

try:
    account.withdraw(500)
except ValueError as error:
    print(f"Could not withdraw: {error}")

print(account)
```

Notice four things working together here:

- `balance=0` is a default parameter in `__init__`, so `BankAccount("Grace")` creates an account starting at `0`.
- `deposit()` and `withdraw()` raise `ValueError` instead of printing error messages themselves. That keeps the class reusable because the method reports what went wrong and lets the caller decide whether to print a message, ask the user again, or write to a log.
- `except ValueError as error:` binds the exception object to the variable `error` so you can print the message that was passed to `raise`.
- Because `raise` exits `withdraw()` immediately before `self.balance -= amount` runs, a rejected withdrawal leaves the balance untouched.

(Also note that the examples and exercises in this unit use whole numbers for money. Floating-point numbers have tiny rounding quirks like `0.1 + 0.2 == 0.30000000000000004`, so sticking to whole units avoids distractions while you focus on classes.)

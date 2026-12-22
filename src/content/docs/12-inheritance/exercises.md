---
title: Unit 12 exercises
sidebar:
  label: Exercises
  order: 2
---

These are the final exercises in the course. Most of them come down to one skill: tracing which version of a method Python will run. Predict the answer on paper before running each snippet.

---

## Warm-ups

### 12.1 Predict which method runs

```python
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        return "moves"

    def stop(self):
        return "stops"


class Boat(Vehicle):
    def move(self):
        return "sails"


class Plane(Vehicle):
    def move(self):
        return "flies"

    def stop(self):
        return "lands"


boat = Boat("Nina")
plane = Plane("Comet")
van = Vehicle("Van")

print(boat.name, boat.move(), boat.stop())
print(plane.name, plane.move(), plane.stop())
print(van.name, van.move(), van.stop())
```

Predict the output, and for each method call (including `__init__`), note which class provided the method.

### 12.2 Predict which method runs, part two

```python
class Robot:
    def __init__(self, name):
        self.name = name

    def greeting(self):
        return "Hello"

    def introduce(self):
        return f"{self.greeting()}, I am {self.name}"


class PirateRobot(Robot):
    def greeting(self):
        return "Ahoy"


class PoliteRobot(Robot):
    def introduce(self):
        return super().introduce() + ". Pleased to meet you."


print(Robot("R2").introduce())
print(PirateRobot("Hook").introduce())
print(PoliteRobot("Jeeves").introduce())
```

Pay close attention to the second line: `PirateRobot` does not define its own `introduce()` method. Predict all three lines before running the code.

### 12.3 The forgotten `super().__init__`

This program is meant to print the school and then `Hi, I am Ada`, but it crashes on the last line:

```python
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hi, I am {self.name}"


class Student(Person):
    def __init__(self, name, school):
        self.school = school


ada = Student("Ada", "Hill School")
print(ada.school)
print(ada.greet())
```

Run it, read the traceback, identify which line Python points to versus where the real bug lives, and fix it.

### 12.4 `isinstance`, true or false

Predict `True` or `False` for each `print()` before running this snippet:

```python
class Animal:
    pass


class Dog(Animal):
    pass


class Cat(Animal):
    pass


rex = Dog()
tom = Cat()
thing = Animal()

print(isinstance(rex, Dog))
print(isinstance(rex, Animal))
print(isinstance(tom, Dog))
print(isinstance(thing, Animal))
print(isinstance(thing, Cat))
print(isinstance(5, int))
print(isinstance("5", int))
```

---

## Core

### 12.5 Shapes

Write a parent class `Shape` that stores a `name` attribute, defines an `area()` method returning `0`, and defines a `describe()` method returning text like `Circle with area 3.14` (calling `self.area()` formatted to two decimal places).

Then write two child classes:

- `Circle`, initialized with `radius`, whose `area()` returns `math.pi * radius ** 2`.
- `Square`, initialized with `side`, whose `area()` returns `side * side`.

Each child's `__init__` should call `super().__init__(...)` with its own shape name (such as `"Circle"`), so callers only pass the measurements (for example `Circle(2)`).

Put several circles and squares into one list, print `describe()` for each shape, and print the combined total area at the end. Then add a `Rectangle` subclass and notice how little existing code you need to change.

### 12.6 Employee and Manager

Write an `Employee` class with `name` and `salary`, a `yearly_pay()` method returning `self.salary`, and a `describe()` method returning `Ada earns 30000 a year` (using `self.yearly_pay()`).

Then write `Manager` as a child of `Employee`. A manager also has a `bonus`, so `Manager.__init__` should call `super().__init__(name, salary)` and store `self.bonus`. Override `yearly_pay()` so it returns `super().yearly_pay() + self.bonus`.

Build a list of staff containing both employees and managers, print `describe()` for everyone, and print the total payroll. Explain why `describe()` includes the bonus for managers even though `Manager` never overrode `describe()`.

### 12.7 Vehicle, Car, and Bike

Write a parent class `Vehicle` with `name` and `wheels`, a `noise()` method returning `"..."`, and a `describe()` method returning text like `Raleigh has 2 wheels and goes ring ring`.

Write two subclasses:

- `Car`, initialized with `name` and `seats` (such as `Car("Fiesta", 5)`). A car always has 4 wheels, so it passes `4` to `super().__init__()`. Its `noise()` returns `"vroom"`, and it overrides `describe()` using `super().describe()` to append the seat count.
- `Bike`, initialized with only `name`. It always passes `2` wheels to `super().__init__()` and its `noise()` returns `"ring ring"`.

Put cars, bikes, and one plain `Vehicle` into a list, print `describe()` for each, and print the total number of wheels across the list.

### 12.8 Only the managers

Using your `Employee` and `Manager` classes from Exercise 12.6, create a list of at least four staff members including at least two managers.

Iterate through the list and use `isinstance()` to print each manager's name, count the managers, and sum their bonuses.

Next, count how many items in the list satisfy `isinstance(person, Employee)`. Before running it, predict whether managers are included in that count. Also explain why accessing `person.bonus` without the `isinstance()` check would crash.

### 12.9 "Is a" or "has a"?

For each pair below, write out whether the relationship is "an X is a Y" (inheritance) or "an X has a Y" (composition / an attribute), and explain your choice. A couple of them have nuances worth thinking through:

1. `Square` and `Shape`
2. `Car` and `Engine`
3. `Student` and `Person`
4. `Library` and `Book`
5. `Penguin` and `Bird`
6. `Playlist` and `Song`
7. `SavingsAccount` and `BankAccount`
8. `Bike` and `Wheel`

---

## Stretch

### 12.10 Kinds of bank account

Start from a `BankAccount` class with `owner`, `balance=0`, `deposit(amount)` and `withdraw(amount)` (both raising `ValueError` for invalid amounts), and a `__str__` showing `Ada has 150`. You can reuse your class from Exercise 11.10.

Write two subclasses:

- `SavingsAccount`, which also takes an interest `rate` (whole percent, defaulting to `2`) and adds an `add_interest()` method that adds `self.balance * self.rate // 100` to the balance and returns the interest added.
- `CheckingAccount`, which also takes an `overdraft` limit (defaulting to `100`) and overrides `withdraw(amount)` so the balance may go negative down to `-self.overdraft`, raising `ValueError` if a withdrawal would exceed that limit.

Test each rule: add interest to a savings account, try overdrawing it, take a checking account below zero within its overdraft, and try pushing past the overdraft limit. Finally, put one of each account type in a list, print each one, and use `isinstance()` to mark the one that earns interest.

### 12.11 A small zoo

Write a parent class `Animal` with `name`, `speak()`, `food()`, and a `__str__` showing `Leo says Roar and eats meat`. Create at least three subclasses with their own sounds and foods, giving at least one an extra attribute (for example a `Parrot` that takes the phrase it says and calls `super().__init__()`).

Then write a `Zoo` class. Because a zoo *has* animals rather than *being* an animal, `Zoo` should be a standalone class holding a list of animals as an attribute:

- `add(animal)` appends an animal to the zoo.
- `feeding_time()` prints one line per animal showing its name and food.
- `count(kind)` returns how many animals in the zoo satisfy `isinstance(animal, kind)`. Notice that you pass a class itself as the argument, such as `zoo.count(Penguin)`.

Populate the zoo, print every animal, run `feeding_time()`, and test `zoo.count()` with a specific subclass as well as `zoo.count(Animal)`. Explain why `zoo.count(Animal)` returns what it does.

---

## Check yourself

Try to do these without looking at your notes:

- Write a subclass that overrides one method while inheriting the rest from its parent.
- Write a subclass `__init__` that calls `super().__init__(...)` and adds a new attribute.
- Trace which method runs when a parent method calls `self.something()` and the child overrides `something()`.
- Spot a missing `super().__init__()` call from an `AttributeError` on a child instance.
- Use `isinstance()` to filter one subclass out of a mixed list.
- Decide between inheritance ("is a") and composition ("has a") for a new problem.

---

## The last exercise

### 12.12 Build something of your own

No prompt and no starter code. From an empty file, build a small program you genuinely want, designed around at least one class of your own. Use inheritance only if the "is a" test holds naturally; plenty of clean programs use one or two standalone classes with no inheritance at all.

If you want ideas to spark something: a habit tracker where each habit tracks its current streak, a small card game with `Card` and `Deck`, a recipe book that saves to JSON, or a quiz where each question checks its own answer.

Follow the same habits from Unit 10: list what data the program holds (attributes) and what actions it performs (methods), get the smallest version running first, read errors before editing, and add one piece at a time.

---

## Where to go next

You have finished the course. You can build programs with variables, conditionals, loops, lists, dictionaries, functions, files, modules, classes, and inheritance, and you can read tracebacks when something breaks. Here is a sensible order for what to explore next:

1. **List comprehensions**, a concise way to build lists in one expression like `[x * 2 for x in numbers]`. They take about twenty minutes to learn and appear everywhere in Python code.
2. **Custom exception classes.** Now that you know inheritance, you can already make your own error types: `class NotEnoughMoney(ValueError): pass` creates a custom exception you can `raise` and catch with `except NotEnoughMoney:`. Try adding one to Exercise 12.10.
3. **More class features**, starting with `__repr__` (which controls how objects display inside printed lists) and `@dataclass` (from the `dataclasses` module, which removes boilerplate from data-holding classes).
4. **Type hints**, optional type annotations like `def add(a: int, b: int) -> int:` that help editors and static checkers catch bugs early.
5. **Automated testing**, using Python's built-in `unittest` module or the popular `pytest` library to verify that your functions and classes behave as expected.
6. **Reading and refining code**, focusing on clear names, small focused functions, and reading open-source Python code written by others.

The official Python tutorial at `docs.python.org/3/tutorial` covers all of these topics, and you now have the foundation to read it comfortably. Above all, keep building small things you actually care about, even if the first draft is rough, and improve them as you go.

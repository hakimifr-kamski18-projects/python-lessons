---
title: Unit 12 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 12.1 Predict which method runs

```text
Nina sails stops
Comet flies lands
Van moves stops
```

Where each method came from:

- `Vehicle.__init__` runs for all three objects because neither `Boat` nor `Plane` defines its own `__init__`.
- `boat.move()` comes from `Boat` (overridden), while `boat.stop()` comes from `Vehicle` (inherited).
- `plane.move()` and `plane.stop()` both come from `Plane` (both overridden).
- `van.move()` and `van.stop()` both come from `Vehicle`; a parent instance never looks down into child classes.

Every lookup follows the same rule: check the object's own class first, then walk up to the parent.

### 12.2 Predict which method runs, part two

```text
Hello, I am R2
Ahoy, I am Hook
Hello, I am Jeeves. Pleased to meet you.
```

For `PirateRobot("Hook").introduce()`, Python does not find `introduce` on `PirateRobot`, so it runs `Robot.introduce`. Inside `Robot.introduce`, Python evaluates `self.greeting()`. Because `self` is Hook (a `PirateRobot`), Python checks `PirateRobot` first and runs `PirateRobot.greeting`, returning `"Ahoy"`. Which override runs depends on the type of `self`, not on which class contained the calling method.

For `PoliteRobot("Jeeves").introduce()`, `super().introduce()` runs `Robot.introduce` to get `"Hello, I am Jeeves"`, and `PoliteRobot` appends `". Pleased to meet you."`.

### 12.3 The forgotten `super().__init__`

```text
AttributeError: 'Student' object has no attribute 'name'
```

The traceback points at `return f"Hi, I am {self.name}"` inside `Person.greet()`, even though `Person.greet()` is completely fine. The actual bug is in `Student.__init__`, which overrode `Person.__init__` without calling `super().__init__(name)`, so `self.name` was never set.

Fixed version:

```python
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hi, I am {self.name}"


class Student(Person):
    def __init__(self, name, school):
        super().__init__(name)
        self.school = school


ada = Student("Ada", "Hill School")
print(ada.school)   # Hill School
print(ada.greet())  # Hi, I am Ada
```

### 12.4 `isinstance`, true or false

```text
True
True
False
True
False
True
False
```

- `isinstance(rex, Animal)` is `True` because `Dog` is a subclass of `Animal`.
- `isinstance(tom, Dog)` is `False` because `Cat` and `Dog` are sibling subclasses, not parent and child.
- `isinstance(thing, Cat)` is `False` because a plain `Animal` is not a `Cat` (the check only walks upwards from child to parent).
- `isinstance("5", int)` is `False` because `"5"` is a `str`, not an `int`.

---

## Core

### 12.5 Shapes

```python
import math


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

    def describe(self):
        return f"{self.name} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        super().__init__("Square")
        self.side = side

    def area(self):
        return self.side * self.side


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


shapes = [Circle(1), Square(3), Circle(2.5), Rectangle(2, 5)]

total = 0
for shape in shapes:
    print(shape.describe())
    total += shape.area()

print(f"Total area: {total:.2f}")
```

Output:

```text
Circle with area 3.14
Square with area 9.00
Circle with area 19.63
Rectangle with area 10.00
Total area: 41.78
```

`Shape.describe()` calls `self.area()`, so every subclass gets formatted output automatically. Adding `Rectangle` required zero edits to `Shape` or to the loop that totals and prints the shapes.

### 12.6 Employee and Manager

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_pay(self):
        return self.salary

    def describe(self):
        return f"{self.name} earns {self.yearly_pay()} a year"


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def yearly_pay(self):
        return super().yearly_pay() + self.bonus


staff = [
    Employee("Ada", 30000),
    Manager("Grace", 40000, 5000),
    Employee("Alan", 28000),
]

for person in staff:
    print(person.describe())

total = 0
for person in staff:
    total += person.yearly_pay()
print(f"Total: {total}")
```

Output:

```text
Ada earns 30000 a year
Grace earns 45000 a year
Alan earns 28000 a year
Total: 103000
```

`describe()` includes the bonus for Grace because it calls `self.yearly_pay()`, and since `self` is a `Manager`, Python dispatches to `Manager.yearly_pay()`. Using `super().yearly_pay() + self.bonus` rather than `self.salary + self.bonus` means that if `Employee.yearly_pay()` ever changes (for instance, to include overtime or a cost-of-living adjustment), `Manager` inherits that change automatically.

### 12.7 Vehicle, Car, and Bike

```python
class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def noise(self):
        return "..."

    def describe(self):
        return f"{self.name} has {self.wheels} wheels and goes {self.noise()}"


class Car(Vehicle):
    def __init__(self, name, seats):
        super().__init__(name, 4)
        self.seats = seats

    def noise(self):
        return "vroom"

    def describe(self):
        return super().describe() + f", with {self.seats} seats"


class Bike(Vehicle):
    def __init__(self, name):
        super().__init__(name, 2)

    def noise(self):
        return "ring ring"


vehicles = [Car("Fiesta", 5), Bike("Raleigh"), Car("Mini", 4), Vehicle("Cart", 3)]

for vehicle in vehicles:
    print(vehicle.describe())

wheels = 0
for vehicle in vehicles:
    wheels += vehicle.wheels
print(f"Wheels in total: {wheels}")
```

Output:

```text
Fiesta has 4 wheels and goes vroom, with 5 seats
Raleigh has 2 wheels and goes ring ring
Mini has 4 wheels and goes vroom, with 4 seats
Cart has 3 wheels and goes ...
Wheels in total: 13
```

Notice how `Car.__init__` and `Bike.__init__` do not need the same parameter list as `Vehicle.__init__`. Each child supplies the fixed wheel count to `super().__init__()` so callers do not have to pass `4` for every car or `2` for every bike.

### 12.8 Only the managers

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def yearly_pay(self):
        return super().yearly_pay() + self.bonus


staff = [
    Employee("Ada", 30000),
    Manager("Grace", 40000, 5000),
    Employee("Alan", 28000),
    Manager("Linus", 45000, 7000),
]

managers = 0
bonuses = 0
for person in staff:
    if isinstance(person, Manager):
        managers += 1
        bonuses += person.bonus
        print(f"Manager: {person.name}")

print(f"{managers} managers, {bonuses} in bonuses")

everyone = 0
for person in staff:
    if isinstance(person, Employee):
        everyone += 1
print(f"{everyone} employees")
```

Output:

```text
Manager: Grace
Manager: Linus
2 managers, 12000 in bonuses
4 employees
```

Managers are included in the `Employee` count because `Manager` is a subclass of `Employee`. Without the `isinstance(person, Manager)` guard, reading `person.bonus` on Ada would crash with `AttributeError: 'Employee' object has no attribute 'bonus'`, because plain `Employee` instances never set `self.bonus`.

### 12.9 "Is a" or "has a"?

1. **A `Square` is a `Shape`.** Inheritance fits.
2. **A `Car` has an `Engine`.** Use composition (an attribute), because a car is not a kind of engine.
3. **A `Student` is a `Person`.** Inheritance can fit *if* your program has other subclasses of `Person` (such as `Teacher`) that share code. If students are the only people in the program, a standalone `Student` class is simpler.
4. **A `Library` has `Book`s.** Use composition (a list attribute holding `Book` objects).
5. **A `Penguin` is a `Bird`.** Inheritance fits, with one classic caveat: if `Bird` defines a `fly()` method, inheriting it onto `Penguin` breaks the assumption that every child can do everything its parent promises.
6. **A `Playlist` has `Song`s.** Use composition (a list attribute).
7. **A `SavingsAccount` is a `BankAccount`.** Inheritance fits (as in Exercise 12.10).
8. **A `Bike` has `Wheel`s.** Use composition (an attribute, often just an integer count as in Exercise 12.7).

Notice that half of these are "has a" relationships. In real software, composition is used far more often than inheritance, and when you are unsure, starting with composition is much easier to adjust later.

---

## Stretch

### 12.10 Kinds of bank account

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


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, rate=2):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.balance * self.rate // 100
        self.balance += interest
        return interest


class CheckingAccount(BankAccount):
    def __init__(self, owner, balance=0, overdraft=100):
        super().__init__(owner, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("A withdrawal must be more than zero")
        if amount > self.balance + self.overdraft:
            raise ValueError(f"That would go past the overdraft of {self.overdraft}")
        self.balance -= amount


savings = SavingsAccount("Ada", 1000, rate=5)
print(f"Interest: {savings.add_interest()}")
print(savings)

try:
    savings.withdraw(2000)
except ValueError as error:
    print(f"Savings: {error}")

checking = CheckingAccount("Grace", 50)
checking.withdraw(120)
print(checking)

try:
    checking.withdraw(100)
except ValueError as error:
    print(f"Checking: {error}")

accounts = [savings, checking, BankAccount("Alan", 10)]
for account in accounts:
    print(account)
    if isinstance(account, SavingsAccount):
        print("  this one earns interest")
```

Output:

```text
Interest: 50
Ada has 1050
Savings: Not enough money, the balance is 1050
Grace has -70
Checking: That would go past the overdraft of 100
Ada has 1050
  this one earns interest
Grace has -70
Alan has 10
```

Each subclass uses inheritance in a distinct way: `SavingsAccount` adds a brand-new method (`add_interest()`) while inheriting `deposit()`, `withdraw()`, and `__str__()` unchanged, whereas `CheckingAccount` overrides `withdraw()` with its overdraft rule while keeping `deposit()` and `__str__()`.

### 12.11 A small zoo

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def food(self):
        return "food"

    def __str__(self):
        return f"{self.name} says {self.speak()} and eats {self.food()}"


class Lion(Animal):
    def speak(self):
        return "Roar"

    def food(self):
        return "meat"


class Parrot(Animal):
    def __init__(self, name, words):
        super().__init__(name)
        self.words = words

    def speak(self):
        return self.words

    def food(self):
        return "seeds"


class Penguin(Animal):
    def food(self):
        return "fish"


class Zoo:
    def __init__(self, name):
        self.name = name
        self.animals = []

    def add(self, animal):
        self.animals.append(animal)

    def feeding_time(self):
        print(f"Feeding time at {self.name}")
        for animal in self.animals:
            print(f"  {animal.name} gets {animal.food()}")

    def count(self, kind):
        total = 0
        for animal in self.animals:
            if isinstance(animal, kind):
                total += 1
        return total


zoo = Zoo("City Zoo")
zoo.add(Lion("Leo"))
zoo.add(Parrot("Polly", "Hello!"))
zoo.add(Penguin("Pingu"))
zoo.add(Penguin("Pebble"))

for animal in zoo.animals:
    print(animal)

print()
zoo.feeding_time()

print()
print(f"Penguins: {zoo.count(Penguin)}")
print(f"Animals: {zoo.count(Animal)}")
```

Output:

```text
Leo says Roar and eats meat
Polly says Hello! and eats seeds
Pingu says ... and eats fish
Pebble says ... and eats fish

Feeding time at City Zoo
  Leo gets meat
  Polly gets seeds
  Pingu gets fish
  Pebble gets fish

Penguins: 2
Animals: 4
```

This program brings inheritance and composition together cleanly: `Lion`, `Parrot`, and `Penguin` inherit from `Animal` ("is a"), while `Zoo` holds a list of `Animal` instances ("has a").

Passing `Penguin` (without parentheses) to `zoo.count(Penguin)` passes the class object itself as an argument, just like passing `len` to `sorted()` in Exercise 6.16. `zoo.count(Animal)` returns `4` because every `Lion`, `Parrot`, and `Penguin` is also an `Animal`.

---

## The last exercise

### 12.12 Build something of your own

There is no single solution to Exercise 12.12. If you got a small version running early, can explain what every class holds and what every method does, read your tracebacks when something broke, and know what feature you would add next, you succeeded.

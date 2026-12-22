---
title: Unit 12 — Inheritance
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`animals.py`](/code/12-inheritance/animals.py), [`mixed_list.py`](/code/12-inheritance/mixed_list.py)

**Prerequisites:** Unit 11 (`__init__`, `self`, attributes, and methods). Make sure you feel comfortable with `self` before diving in, because inheritance builds directly on it.

Imagine writing two classes, `Dog` and `Cat`, that behave almost identically:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name} is {self.age} and says {self.speak()}"

    def have_birthday(self):
        self.age += 1

    def speak(self):
        return "Woof"


class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name} is {self.age} and says {self.speak()}"

    def have_birthday(self):
        self.age += 1

    def speak(self):
        return "Meow"


print(Dog("Rex", 3).describe())
print(Cat("Tom", 5).describe())
```

Only a single string (`"Woof"` vs. `"Meow"`) differs between those two classes, while `__init__`, `describe()`, and `have_birthday()` are duplicated word for word. If you later fix a bug in `describe()` or add a `rename()` method, you have to edit both classes, and a third time if you add `Bird`.

**Inheritance** lets you put the shared behaviour in one class and build specialized classes on top of it without copying code.

## 1. Inheriting from a parent class

Open [`animals.py`](/code/12-inheritance/animals.py) to run this example.

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} is {self.age} and says {self.speak()}"

    def have_birthday(self):
        self.age += 1


class Hamster(Animal):
    pass


nibbles = Hamster("Nibbles", 1)
nibbles.have_birthday()
print(nibbles.describe())   # Nibbles is 2 and says ...
```

Putting `(Animal)` after `class Hamster` tells Python that `Hamster` inherits from `Animal`. `Animal` is the **parent class** (also called the base class or superclass), and `Hamster` is the **child class** (or subclass).

Even though `Hamster` has only `pass` in its body, `Hamster("Nibbles", 1)`, `nibbles.have_birthday()`, and `nibbles.describe()` all work automatically. A child class inherits every method from its parent, including `__init__`.

When you call a method like `nibbles.describe()`, Python performs **method lookup** from the bottom up: it checks `Hamster` first, does not find `describe` there, moves up to `Animal`, finds `describe`, and runs it with `nibbles` as `self`.

Also remember that Python reads files from top to bottom, so the parent class must be defined above any child class that inherits from it. Putting `Hamster(Animal)` above `class Animal:` raises `NameError: name 'Animal' is not defined`.

## 2. Overriding a method

To customize a behaviour in a child class, **override** the method by defining a method with the exact same name inside the child class:

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} is {self.age} and says {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


print(Dog("Rex", 3).describe())   # Rex is 3 and says Woof
print(Cat("Tom", 5).describe())   # Tom is 5 and says Meow
```

Look closely at what happens when `Dog("Rex", 3).describe()` runs:

1. Python looks for `describe` on `Dog`, does not find it, and finds `Animal.describe`.
2. Inside `Animal.describe`, Python runs `self.speak()`.
3. Because `self` is the `Dog` instance (`Rex`), Python looks for `speak` starting in `Dog` first, finds `Dog.speak`, and gets `"Woof"`.

Even though `describe()` was written in `Animal`, calling `self.speak()` still dispatches to the child class's overridden method. The parent method automatically works with any child class you create later without knowing those child classes exist.

Watch out for one subtle bug when overriding: if you accidentally misspell the method name in the child (say `def speek(self):`), Python raises no error at all. Calling `describe()` simply looks for `speak`, misses your typo, and silently falls back to the parent's `"..."`.

## 3. Extending the parent with `super()`

Often a child class needs an extra attribute that its parent does not have. For example, a `GuideDog` has an `owner` in addition to a `name` and `age`.

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} is {self.age} and says {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof"


class GuideDog(Dog):
    def __init__(self, name, age, owner):
        super().__init__(name, age)
        self.owner = owner


buddy = GuideDog("Buddy", 4, "Sam")
print(buddy.name, buddy.owner)   # Buddy Sam
print(buddy.describe())          # Buddy is 4 and says Woof
```

Defining `__init__` in `GuideDog` overrides the parent's `__init__`, so the parent's initialization will not run unless you call it explicitly. `super()` gives you access to the parent class's methods from inside a child class. Calling `super().__init__(name, age)` runs `Animal.__init__` to set `self.name` and `self.age`, and then `GuideDog.__init__` sets `self.owner`.

Keep three rules in mind when using `super()`:

- **Never pass `self` to `super().__init__(...)`.** `super()` already binds `self` for you, so writing `super().__init__(self, name, age)` causes a `TypeError` saying one too many arguments were given.
- **Always include the parentheses on `super()`.** Writing `super.__init__(name, age)` raises a confusing `TypeError` mentioning a `super` descriptor.
- **Call `super().__init__(...)` first** so that all parent attributes exist before the child's code uses them.

If you forget `super().__init__(...)` altogether, the error shows up later rather than inside `__init__`, as an `AttributeError` (for example `'GuideDog' object has no attribute 'name'`) the first time any method tries to read an attribute the parent was supposed to set. Whenever a child instance is missing a parent attribute, check `__init__` for a missing `super().__init__()` call.

`super()` works on any method, not just `__init__`, allowing a child to extend the parent's result rather than replacing it completely:

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"This is {self.name}"


class GuideDog(Animal):
    def __init__(self, name, owner):
        super().__init__(name)
        self.owner = owner

    def describe(self):
        return super().describe() + f", who guides {self.owner}"


print(GuideDog("Buddy", "Sam").describe())
# This is Buddy, who guides Sam
```

## 4. Checking types with `isinstance()`

Open [`mixed_list.py`](/code/12-inheritance/mixed_list.py) to try this and the next section.

```python
class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    pass


class Cat(Animal):
    pass


rex = Dog("Rex")
print(isinstance(rex, Dog))      # True
print(isinstance(rex, Animal))   # True
print(isinstance(rex, Cat))      # False
print(isinstance("hello", str))  # True
```

`isinstance(obj, ClassName)` returns `True` if `obj` is an instance of `ClassName` **or any subclass of `ClassName`**. Because `Dog` inherits from `Animal`, `isinstance(rex, Animal)` is `True`, whereas `type(rex) == Animal` would be `False` because `type()` only checks the exact class. That is why `isinstance()` is the right way to check types in Python, and it works on built-in types like `int` and `str` too.

With your own classes, reach for `isinstance()` sparingly. If you find yourself writing a long `if isinstance(x, Dog): ... elif isinstance(x, Cat): ...` chain, that logic usually belongs inside an overridden method on each class instead.

## 5. Polymorphism: one call, many answers

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


class Bird(Animal):
    def speak(self):
        return "Tweet"


animals = [Dog("Rex"), Cat("Tom"), Bird("Tweety"), Dog("Fido")]

for animal in animals:
    print(f"{animal.name}: {animal.speak()}")
```

A single list can hold instances of different subclasses, and the loop calls `animal.speak()` on every item without ever checking which subclass it is. Each object responds using its own version of `speak()`.

If you later add a `Cow(Animal)` class and put a `Cow` into `animals`, the loop does not need a single line changed. In object-oriented programming, having different types respond to the same method call in their own ways is called **polymorphism**, and it is the main practical payoff of inheritance.

## 6. When not to use inheritance

Knowing when *not* to use inheritance is just as important as knowing how to write it.

Apply the **"is a" vs. "has a"** test by reading the relationship out loud:

- "A `Dog` **is an** `Animal`" makes sense, so `Dog(Animal)` is a good fit for inheritance.
- "A `SavingsAccount` **is a** `BankAccount`" makes sense, so inheritance fits.
- "A `Car` **is an** `Engine`" is false. A car **has an** engine.
- "A `ShoppingCart` **is an** `Item`" is false. A shopping cart **has** (holds) items.

Whenever the true sentence uses "has" or "holds", do not inherit. Instead, store the other object (or a list of objects) as an attribute, just like `ShoppingCart` did in Exercise 11.15. That pattern is called **composition**, and in real programs it is far more common than inheritance.

Also prefer plain, standalone classes by default. Only introduce a parent class when you genuinely have two or more classes that share behaviour and satisfy the "is a" test, and keep inheritance hierarchies shallow (one parent and a handful of children is much easier to follow than a five-level chain).

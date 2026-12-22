---
title: Unit 10 — Modules and what comes next
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`main_guard.py`](/code/10-modules-and-beyond/main_guard.py), [`modules_demo.py`](/code/10-modules-and-beyond/modules_demo.py), [`my_tools.py`](/code/10-modules-and-beyond/my_tools.py), [`use_my_tools.py`](/code/10-modules-and-beyond/use_my_tools.py)

**Prerequisites:** Units 00 to 09. This unit is lighter than the last few on purpose, bringing together everything you have learned so far before classes arrive in Unit 11.

Up to now, almost every line of code in your programs has been something you wrote yourself. As your programs grow, you will quickly run into problems that thousands of programmers have already solved, like generating random numbers, working with dates, or calculating statistics. You will also start writing programs large enough that keeping everything in a single file becomes messy.

Python solves both problems with **modules**.

## 1. Importing modules

You have already used `import random` in Unit 04 and `import json` in Unit 09. A **module** is simply a Python file containing functions, variables, or other definitions that you can bring into your own program and reuse.

```python
import random

print(random.randint(1, 6))
print(random.choice(["rock", "paper", "scissors"]))
```

The `import` statement loads the module and makes it available by name. You then reach into the module with a dot, so `random.randint` means the `randint` function that lives inside `random`.

### The three ways to import

Python gives you three ways to write an `import` statement. They all load the same code and differ only in how you refer to the names afterwards.

```python
# 1. Import the module and use it with a dot
import random
print(random.randint(1, 6))
```

```python
# 2. Import specific names directly
from random import randint
print(randint(1, 6))
```

```python
# 3. Import the module under a shorter alias
import random as rnd
print(rnd.randint(1, 6))
```

The first style is the best default. Keeping the module name in front of the dot makes your code easier to read later because `random.randint` immediately tells you where the function came from, whereas a bare `randint` forces you to scroll to the top of the file to check.

The third style uses an **alias** (a shorter local name for the module). You will see this often with popular third-party libraries that have longer names, such as `import numpy as np`.

The second style is convenient when you only need one or two well-known names, but watch out for a variation of it called a **star import**:

```python
from math import *

sqrt(16)
```

A star import pulls every public name from the module directly into your file without listing them. That hides where names come from and can silently overwrite your own variables or functions if they happen to share a name with something in the module. Avoid star imports in your own code, and recognise them when you see them in older tutorials.

### When a module does not exist

If you misspell a module name or try to import a third-party library that is not installed yet, Python raises `ModuleNotFoundError`.

```python
import maths   # ModuleNotFoundError: No module named 'maths'
```

When you see that error, check the spelling first. If the name is right and it is not part of Python's built-in library, you need to install it.

## 2. A tour of the standard library

Open [`modules_demo.py`](/code/10-modules-and-beyond/modules_demo.py) to run and experiment with these examples. Python ships with a large collection of built-in modules called the **standard library**. You do not need to memorize it, only to know a few useful modules and how to look up the rest.

### `random`

```python
import random

random.randint(1, 6)              # whole number from 1 to 6, both included
random.uniform(1.5, 4.0)          # decimal (float) between 1.5 and 4.0
random.choice(["a", "b", "c"])    # one random item from a sequence
random.sample(items, 3)           # three distinct items without repeats
random.shuffle(items)             # shuffles a list in place
```

Notice that `random.shuffle(items)` modifies the list in place and returns `None`, just like `list.sort()` and `list.append()` from Unit 06.

The numbers `random` produces are **pseudorandom**, meaning they come from a mathematical formula that starts from an initial value called a **seed**. Normally Python chooses a fresh seed each time your program runs, so you get different numbers every time. If you call `random.seed(5)` yourself, Python starts from that exact seed and produces the exact same sequence on every run. That is very handy when debugging or testing code that relies on randomness.

### `math`

```python
import math

math.sqrt(16)         # 4.0
math.pi               # 3.141592653589793
math.floor(3.7)       # 3
math.ceil(3.2)        # 4
math.factorial(5)     # 120
```

Notice the subtle difference between `math.floor()` and `int()` on negative numbers. `int(-3.7)` truncates toward zero and gives `-3`, whereas `math.floor(-3.7)` rounds down toward negative infinity and gives `-4`.

### `datetime`

```python
import datetime

now = datetime.datetime.now()
print(now.year, now.month, now.day)
print(now.strftime("%Y-%m-%d %H:%M"))
```

`strftime()` formats a date and time as a string using `%` format codes. Nobody memorizes all of those codes, so look up "python strftime" whenever you need a specific format. You can also parse a date string into a `datetime` object with `datetime.datetime.strptime()`, and subtracting two dates gives a `timedelta` object whose `.days` attribute tells you how many days separate them.

### `statistics`

```python
import statistics

numbers = [4, 7, 2, 9, 4]

statistics.mean(numbers)        # 5.2
statistics.median(numbers)      # 4
statistics.mode(numbers)        # 4
```

You already know how to compute averages and counts by hand with loops, and `statistics` saves you from rewriting them when you just need the answer.

### `pathlib`

```python
from pathlib import Path

Path("data.txt").exists()
Path(".").iterdir()             # items in the current folder
```

You do not need `pathlib` for the exercises in this course, but it is good to know it exists whenever you want to check whether a file exists, inspect a directory, or build file paths cleanly across operating systems.

### Using the documentation

The standard library contains hundreds of modules, and no programmer knows all of them. Two habits matter far more than memorizing module lists: search for how to solve a problem in Python expecting a standard library answer first, and get comfortable checking the official documentation at `docs.python.org`, which is accurate, searchable, and usually clearer than random blog posts.

## 3. Splitting your own code across files

Open [`my_tools.py`](/code/10-modules-and-beyond/my_tools.py) and [`use_my_tools.py`](/code/10-modules-and-beyond/use_my_tools.py) to see a two-file program in action.

Your own `.py` files are modules too. If `my_tools.py` defines some helper functions, another file in the same folder can import it by filename (without the `.py` extension).

```python
# my_tools.py
def get_number(prompt):
    ...
```

```python
# use_my_tools.py
import my_tools

age = my_tools.get_number("Age: ")
```

Once a program grows past a couple of hundred lines, keeping everything in one file gets tiring to navigate. Putting reusable helper functions in one file and the main program in another is the simplest way to keep a project organised.

### The main guard

Open [`main_guard.py`](/code/10-modules-and-beyond/main_guard.py). In real Python files, you will frequently see this block near the bottom:

```python
def main():
    print("Running the program")

if __name__ == "__main__":
    main()
```

This `if` check is called the **main guard**, and it solves a specific problem. Whenever one file imports another, Python executes all top-level code in the imported file (everything that is not tucked inside a function definition). If `my_tools.py` has a few test `print()` statements at the bottom, those statements would run every time another program imports `my_tools`.

Python sets a special built-in variable called `__name__` in every file. When you run a file directly, Python sets `__name__` to the string `"__main__"`. When that same file is imported by another file, `__name__` is set to the module's name (such as `"my_tools"`) instead.

So `if __name__ == "__main__":` simply asks whether this file is the one being run directly. Try running `main_guard.py` directly to see its message, then import it from another file and notice that the message stays quiet.

## 4. Installing third-party packages

The standard library is what comes bundled with Python. Everything else written by the wider Python community lives on the Python Package Index (PyPI) and is installed as a **package** using `pip`.

Installing packages is done from a terminal rather than a Run button (most editors have a built-in Terminal panel you can open from the menu).

```text
python3 -m pip install requests
```

Prefer `python3 -m pip install ...` over a bare `pip install ...`. Running `pip` through `python3 -m` guarantees you install the package into the same Python installation that `python3` uses, avoiding the common frustration of installing a package and still getting `ModuleNotFoundError`.

### Virtual environments

If you install every package directly into your system Python, all your projects share one pile of packages, which breaks as soon as two projects need different versions of the same library. The standard solution is a **virtual environment**, which is an isolated folder of packages dedicated to a single project.

```text
python3 -m venv .venv
source .venv/bin/activate          # Linux and macOS
.venv\Scripts\activate             # Windows
python3 -m pip install requests
```

Nothing in this course requires third-party packages or virtual environments, so you do not need to memorize these commands yet. Knowing the concept and the words "virtual environment" means you will recognise them immediately when a tutorial brings them up.

### A quick safety note

Be careful about what you install from PyPI. Third-party packages run with the same permissions as your own code, and malicious packages sometimes use names that look almost identical to popular libraries. Double-check the spelling of any package name before installing it, and stick to well-known packages with an active user base.

## 5. A few remaining language features

Before moving on to classes, here are a few short features you are likely to encounter in other people's code.

### Checking for `None`

You have met `None` several times as Python's value for "no value". When you want to check whether a variable is `None`, use `is` rather than `==`:

```python
result = None

if result is None:
    print("there is nothing there")
```

`is` checks whether two expressions refer to the exact same object, and `is None` (or `is not None`) is the universal Python convention.

Compare that with `if not result:`, which uses truthiness from Unit 03. `if not result:` is also true when `result` is `0`, `""`, or an empty list, so choose `is None` whenever `0` or an empty string is a valid value you do not want to treat as missing.

### Conditional expressions

A **conditional expression** is a one-line `if`/`else` that produces a value:

```python
mark = "x" if done else " "
```

That does the exact same thing as:

```python
if done:
    mark = "x"
else:
    mark = " "
```

Read it out loud as `"x" if done, otherwise " "`. It is useful to recognise when reading code, though the regular `if`/`else` block is often clearer for anything longer than a few words.

### Passing functions as arguments

In Unit 06 (Exercise 6.16) and Unit 07, you saw that functions can be passed as arguments to other functions without parentheses:

```python
words = ["banana", "fig", "apple"]
print(sorted(words, key=len))
print(sorted(words, key=str.lower))
```

Here `sorted()` calls the function you gave to `key` on each item in the list and uses the returned values to decide the order.

### Topics outside this course

Units 11 and 12 cover **classes** and **inheritance**. A few other features you will see in real Python code are intentionally left outside this course, and every one of them is a smaller step than loops or functions were:

- **List comprehensions**, a compact syntax for building a list in one expression, such as `[x * 2 for x in numbers]`.
- **Decorators**, lines starting with `@` placed above a function definition to modify how that function behaves.
- **Generators and `yield`**, a way for functions to produce values one at a time on demand instead of building a whole list in memory.
- **Type hints**, optional annotations on parameters and return values such as `def add(a: int, b: int) -> int:` that external tools can check.
- **Custom exception classes**, defining your own error types by subclassing `Exception` or `ValueError` (which will make complete sense once you finish Unit 12).
- **Async programming**, a style for juggling many waiting tasks (like network requests) concurrently.

## 6. Writing a small program from scratch

The last exercise in this unit asks you to open an empty file and build something small of your own using everything from Units 00 to 10. Before you start, keep five practical habits in mind:

- Start by deciding what data your program needs and what the smallest working version looks like.
- Run your code frequently in small steps instead of writing fifty lines before testing anything.
- Read error messages carefully before changing code.
- Break repeated or logical chunks into functions.
- Test with a small, simple case first before expanding.

Keep whatever you build. After Unit 11, it is a great exercise to revisit your program and see whether any of its data fits a class even better than a dictionary.

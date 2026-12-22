---
title: Unit 10 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 10.1 Predict the output

With `random.seed(1)` in place, both runs produce the exact same number (`18` on current Python). Remove the `seed` line and the two runs produce different numbers.

`random.seed(n)` sets the starting point for Python's pseudorandom number generator. It does not make the sequence any less random in shape, it simply makes it repeatable so the same seed always produces the exact same sequence of values.

Repeatable randomness is essential for debugging and testing. If a bug only happens on certain random outcomes, setting a fixed seed lets you replay the exact run that failed. Automated tests also use fixed seeds so they can expect a specific answer every time they run.

### 10.2 Import styles

```python
# Original: import the module
import math
print(math.sqrt(25))
```

```python
# Import the name directly
from math import sqrt
print(sqrt(25))
```

```python
# Import with an alias
import math as m
print(m.sqrt(25))
```

The first style (`import math`) is usually the best choice because `math.sqrt` immediately tells any reader where the function came from. Direct imports (`from math import sqrt`) are fine when you only need one or two unambiguous names, and aliases (`import math as m`) are helpful when a module has a long name.

### 10.3 The star import

`from math import *` copies every public name from `math` directly into your file's namespace. That causes two practical problems:

1. **It hides where names come from.** Seeing `sqrt(16)` in a long file gives you no clue whether it came from `math`, another imported module, or a function defined in your own file.
2. **It can silently overwrite your own names.** If you already have a variable or function called `floor` and then run `from math import *`, Python replaces your `floor` with `math.floor` without any warning or error, leading to confusing bugs far away from the import line.

The simplest rule is never to use star imports.

---

## Core

### 10.4 Dice roller

```python
import random

how_many = int(input("How many dice? "))
sides = int(input("How many sides? "))

total = 0
rolls = []

for i in range(how_many):
    roll = random.randint(1, sides)
    rolls.append(roll)
    total += roll
    print(f"Die {i + 1}: {roll}")

print(f"Total: {total}")
print(f"Average: {total / how_many:.2f}")

print()

# Roll a six-sided die 1,000 times
counts = {}

for i in range(1000):
    roll = random.randint(1, 6)
    counts[roll] = counts.get(roll, 0) + 1

for face in sorted(counts):
    print(f"{face}: {counts[face]}")
```

The six counts should land roughly around 166 each without being identical. Genuine randomness is lumpier than most people expect, so seeing numbers like 154 and 181 is completely normal. Also remember that `random.randint(1, 6)` includes both endpoints (`1` and `6`), unlike `range()`.

### 10.5 Random password generator

```python
import random
import string

length = int(input("Password length: "))

allowed = string.ascii_letters + string.digits + "!@#$%^&*"

password = ""
for i in range(length):
    password += random.choice(allowed)

print(password)
```

You should not use `random` for real passwords because its pseudorandom generator is designed for games and simulations, not security. Someone who observes enough outputs from `random` can predict future values and guess generated passwords.

For real passwords or security tokens, Python provides the `secrets` module in the standard library, which draws from the operating system's cryptographically secure source of randomness. The code looks almost identical:

```python
import secrets
password += secrets.choice(allowed)
```

### 10.6 Coin flip statistics

```python
import random

flips = 1000
heads = 0
tails = 0

for i in range(flips):
    if random.choice(["heads", "tails"]) == "heads":
        heads += 1
    else:
        tails += 1

print(f"Heads: {heads} ({heads / flips * 100:.1f}%)")
print(f"Tails: {tails} ({tails / flips * 100:.1f}%)")
```

With 1,000 flips, the percentages typically wander a few points above or below 50%. When you bump `flips` to 100,000, the percentages stay much closer to 50.0%. That is the law of large numbers in action: as the number of trials grows, the observed proportion settles closer to the true probability.

### 10.7 Pick a random name

```python
import random

names = []

while True:
    name = input("Name (or 'done'): ").strip()
    if name.lower() == "done":
        break
    if name:
        names.append(name)

if not names:
    print("No names entered")
else:
    print(f"Chosen: {random.choice(names)}")

    if len(names) >= 3:
        print("Three of you:")
        for name in random.sample(names, 3):
            print(f"  {name}")
    else:
        print("Not enough names to pick three")
```

`random.choice()` picks one element at a time and can return the same element again if you call it repeatedly. `random.sample(names, 3)` selects three distinct elements without replacement, so nobody gets picked twice. Checking `len(names) >= 3` first avoids a `ValueError`, which `random.sample()` raises if you ask for more items than the list contains.

### 10.8 Dates

```python
import datetime

text = input("Birth date (YYYY-MM-DD): ").strip()
birth = datetime.datetime.strptime(text, "%Y-%m-%d")
now = datetime.datetime.now()

difference = now - birth

print(f"That was {difference.days} days ago")
print(f"That is about {difference.days // 365} years")
print(f"You were born in {birth.year}")

weekday = birth.strftime("%A")
print(f"That was a {weekday}")
```

Subtracting two `datetime` objects yields a `timedelta`, and `.days` extracts the whole number of days between them. Dividing by `365` is an approximation that ignores leap years and can be off by one around a person's birthday.

`strftime("%A")` formats the date as the full weekday name. If the user types something that does not match `YYYY-MM-DD`, `strptime()` raises a `ValueError`, which you can handle with a `try`/`except` validation loop from Unit 05.

### 10.9 Your own module

`input_helpers.py`:

```python
def get_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("That is not a whole number, try again")


def get_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("You have to type something")


if __name__ == "__main__":
    print(get_number("Test: "))
```

And the program that imports it (in the same folder):

```python
import input_helpers

name = input_helpers.get_text("Name: ")
age = input_helpers.get_number("Age: ")

print(f"{name} is {age}")
```

The main guard stops `print(get_number("Test: "))` from running when the second file imports `input_helpers`. To see the problem it solves, try temporarily removing the `if __name__ == "__main__":` line and running the second file: the `Test: ` prompt will appear before your main program even asks for a name.

### 10.10 A geometry helper module

`shapes.py`:

```python
import math


def rectangle_area(width, height):
    return width * height


def circle_area(radius):
    return math.pi * radius ** 2


def triangle_area(base, height):
    return base * height / 2


if __name__ == "__main__":
    print(rectangle_area(3, 4))
```

And the program that uses it:

```python
import shapes

print("1. Rectangle  2. Circle  3. Triangle")
choice = input("Which shape? ").strip()

if choice == "1":
    width = float(input("Width: "))
    height = float(input("Height: "))
    print(f"Area: {shapes.rectangle_area(width, height):.2f}")

elif choice == "2":
    radius = float(input("Radius: "))
    print(f"Area: {shapes.circle_area(radius):.2f}")

elif choice == "3":
    base = float(input("Base: "))
    height = float(input("Height: "))
    print(f"Area: {shapes.triangle_area(base, height):.2f}")

else:
    print("I did not understand that")
```

Notice that `shapes.py` never calls `input()` or `print()` inside its area functions. Keeping calculation functions separate from user interaction is a core design habit because it lets you reuse `shapes.py` in any program, whether it uses a terminal menu, a web app, or a batch script.

---

## Stretch

### 10.11 Reaction timer

```python
import random
import time

input("Press Enter to start...")
print("Wait for it...")

time.sleep(random.uniform(1.5, 4.0))

start = time.perf_counter()
input("NOW! Press Enter!")
elapsed = time.perf_counter() - start

print(f"Your reaction time: {elapsed:.3f} seconds")

if elapsed < 0.25:
    print("That is suspiciously fast. Did you press Enter early?")
```

`time.sleep()` pauses execution for the given number of seconds and accepts floats, while `random.uniform(1.5, 4.0)` picks a random float in that range. Both `time.time()` and `time.perf_counter()` work for measuring elapsed time, though `time.perf_counter()` is preferred for timing short durations because it has higher resolution and is unaffected if the system clock adjusts mid-run.

### 10.12 Number guessing with a limit

```python
import random


def play():
    secret = random.randint(1, 100)

    for attempt in range(7):
        guess = int(input(f"Guess {attempt + 1}/7: "))

        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print(f"Correct in {attempt + 1}")
            return True

    print(f"Out of guesses. It was {secret}")
    return False


play()
```

Returning `True` or `False` lets any caller know whether the player won without having to parse printed text.

The guaranteed strategy is **binary search**: always guess the middle of the remaining possible range. Starting from 1 to 100, you guess 50, then 25 or 75, and so on. Each guess cuts the remaining candidates in half, and seven guesses are always enough because `2 ** 7` is `128`, which is larger than `100`.

Here is the computer playing binary search against itself (using `import random` from above):

```python
def computer_play():
    secret = random.randint(1, 100)
    low = 1
    high = 100

    for attempt in range(7):
        guess = (low + high) // 2
        print(f"Guess {attempt + 1}: {guess}")

        if guess == secret:
            print(f"Found it in {attempt + 1}")
            return
        elif guess < secret:
            low = guess + 1
        else:
            high = guess - 1

    print("Failed")
```

`low` and `high` track the narrowest range that can still contain `secret`. Whenever the guess is too low, everything up to and including `guess` is ruled out, so `low` becomes `guess + 1`. Whenever it is too high, `high` becomes `guess - 1`.

### 10.13 Rock paper scissors tournament

```python
import random

moves = ["rock", "paper", "scissors"]


def beats(a, b):
    return (
        (a == "rock" and b == "scissors")
        or (a == "scissors" and b == "paper")
        or (a == "paper" and b == "rock")
    )


# Part 1: two random players
first_wins = 0
second_wins = 0
draws = 0

for i in range(1000):
    first = random.choice(moves)
    second = random.choice(moves)

    if first == second:
        draws += 1
    elif beats(first, second):
        first_wins += 1
    else:
        second_wins += 1

print(f"First: {first_wins}, Second: {second_wins}, Draws: {draws}")

# Part 2: random player against always-rock
wins = 0
losses = 0
draws = 0

for i in range(1000):
    random_move = random.choice(moves)
    fixed_move = "rock"

    if random_move == fixed_move:
        draws += 1
    elif beats(random_move, fixed_move):
        wins += 1
    else:
        losses += 1

print(f"Wins: {wins}, Losses: {losses}, Draws: {draws}")
```

In both simulations, wins, losses, and draws each land near one-third (roughly 333 out of 1,000).

The intuition that the random player should win two-thirds of the time against always-rock breaks down as soon as you check the three possible moves: paper beats rock (one-third win), scissors loses to rock (one-third loss), and rock ties rock (one-third draw). Always-rock does just as well as random play against a random opponent. It only loses consistently to a player who notices the pattern and switches to always-paper.

### 10.14 Shuffle and sort

```python
import random

names = ["Ada", "Grace", "Alan", "Barbara", "Edsger"]

random.shuffle(names)
print("Shuffled:", names)

print("Sorted:", sorted(names))
print("By length:", sorted(names, key=len))
print("Longest first:", sorted(names, key=len, reverse=True))
```

`random.shuffle()` modifies the list in place and returns `None`, whereas `sorted()` builds and returns a new sorted list while leaving `names` untouched. That is the same distinction you saw between `list.sort()` and `sorted()` in Unit 06.

If you ever want a shuffled copy of a list without mutating the original, `random.sample(names, len(names))` returns a new list with all the same items in random order.

### 10.15 Split your to-do list

`todo_lib.py`:

```python
import json


def load_todos(filename):
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except ValueError:
        print("The save file is damaged, starting fresh")
        return []


def save_todos(filename, todos):
    with open(filename, "w") as file:
        json.dump(todos, file, indent=2)


def show_todos(todos):
    if not todos:
        print("(nothing to do)")
        return
    for i, todo in enumerate(todos, start=1):
        print(f"{i}. {todo}")


def get_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Please enter a number")


if __name__ == "__main__":
    print("This is the library file. Run todo.py instead.")
```

`todo.py`:

```python
import todo_lib

FILENAME = "todos.json"

todos = todo_lib.load_todos(FILENAME)

while True:
    print()
    todo_lib.show_todos(todos)

    print("\n1. Add  2. Remove  3. Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        todos.append(input("What? ").strip())
        todo_lib.save_todos(FILENAME, todos)
    elif choice == "2":
        index = todo_lib.get_number("Which number? ")
        if 1 <= index <= len(todos):
            print(f"Removed: {todos.pop(index - 1)}")
            todo_lib.save_todos(FILENAME, todos)
        else:
            print("No such item")
    elif choice == "3":
        break
```

Notice that `filename` is now a parameter to `load_todos()` and `save_todos()` rather than a hardcoded string inside the library. That means `todo_lib.py` can manage multiple separate lists or be tested with a temporary filename without touching your real save file.

---

## The last exercise

### 10.16 Write something you want

There is no single solution to Exercise 10.16. Whatever small program you built and understand is the right answer.

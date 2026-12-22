---
title: Unit 10 exercises
sidebar:
  label: Exercises
  order: 2
---

These exercises are lighter than the last few units on purpose. The final exercise asks you to build something of your own using everything from Units 00 to 10 before the course moves on to classes.

---

## Warm-ups

### 10.1 Predict the output

```python
import random

random.seed(1)
print(random.randint(1, 100))
```

Run it twice and see whether it prints the same answer both times. Then remove the `random.seed(1)` line and run it twice again.

Explain what `random.seed()` does and why you would ever want random numbers that repeat.

### 10.2 Import styles

Rewrite this snippet using the other two import styles:

```python
import math
print(math.sqrt(25))
```

Which of the three styles do you prefer, and why?

### 10.3 The star import

Why is this considered bad practice?

```python
from math import *
```

Give two concrete problems it can cause.

---

## Core

### 10.4 Dice roller

Ask how many dice to roll and how many sides each die has. Roll them, print each result, and print the total and the average.

Then roll a six-sided die 1,000 times and print how many times each face came up, using the dictionary counting pattern from Unit 08. The counts should be roughly equal without being identical.

### 10.5 Random password generator

Ask how long the password should be, then generate one made of letters, digits, and a few punctuation characters.

Use `random.choice()` on a string of allowed characters, building the password one character at a time. The standard library's `string` module gives you ready-made character sets:

```python
import string
print(string.ascii_letters)  # all upper and lower case letters
print(string.digits)         # 0 to 9
print(string.punctuation)    # punctuation marks such as ! # $ % & ?
```

You should not use `random` to generate a real password. Explain why not.

### 10.6 Coin flip statistics

Flip a coin 1,000 times and count the heads and tails. Print both the counts and the percentages.

Run the program a few times and notice how much the percentages wander around 50%. Then increase the count to 100,000 flips and see how much closer they stay to 50%.

### 10.7 Pick a random name

Ask for a list of names, one per line, until the user types `done`. Pick one name at random and print it.

Then add a second output that picks three different names without repeating anyone, using `random.sample()`. Make sure your program handles the case where fewer than three names were entered.

### 10.8 Dates

Ask the user for a birth date in the format `YYYY-MM-DD`. Work out how many days ago that was, roughly how old the person is in years (dividing the days by 365 is fine), and what day of the week they were born on.

`datetime.datetime.strptime()` parses a string into a `datetime` object according to a format string:

```python
import datetime
birth = datetime.datetime.strptime(text, "%Y-%m-%d")
now = datetime.datetime.now()
```

Subtracting the two dates (`now - birth`) returns a `timedelta` object whose `.days` attribute holds the number of days between them.

### 10.9 Your own module

Take the input validation functions from Unit 09 (`get_number` and `get_text`) and put them in a file called `input_helpers.py`.

Write a second file in the same folder that imports `input_helpers` and calls `input_helpers.get_number(...)` and `input_helpers.get_text(...)`.

Add a main guard (`if __name__ == "__main__":`) to `input_helpers.py` with a test line underneath it, and verify that the test line runs when you execute `input_helpers.py` directly but does not run when the second file imports it.

### 10.10 A geometry helper module

Create a module called `shapes.py` containing functions for the area of a rectangle, a circle (using `math.pi`), and a triangle.

Then write a separate program in the same folder that imports `shapes`, asks the user which shape they want, gathers the measurements, and prints the area.

---

## Stretch

### 10.11 Reaction timer

Show the user a prompt, wait a random number of seconds, tell them to press Enter, and measure how long they took.

```python
import time
time.sleep(2)   # pause for 2 seconds
time.time()     # current time in seconds
```

The difference between two `time.time()` calls gives the elapsed time. (You can also look into `time.perf_counter()`, which is even better for timing short intervals.)

### 10.12 Number guessing with a limit

Rewrite the number guessing game so the player gets seven guesses for a secret number between 1 and 100, and if they run out, the secret is revealed.

Then figure out the guaranteed winning strategy. With a range of 1 to 100 and seven guesses, how can you guarantee finding the number every time? Write a function where the computer plays that strategy against itself and prints each guess.

This strategy is called **binary search** (cutting the remaining range in half on every guess). Try working it out yourself before checking the solution.

### 10.13 Rock paper scissors tournament

Write a program where the computer simulates 1,000 rounds of rock paper scissors between two players that both pick moves at random. Count how many rounds player one wins, how many player two wins, and how many end in a draw.

Next, simulate 1,000 rounds where player one picks at random and player two always picks `"rock"`. Before running it, write down your prediction for how often the random player wins, loses, and draws. Then run the simulation and compare.

Many people guess that the random player wins about two-thirds of the time. Explain why that guess is wrong and why the actual result comes out the way it does.

### 10.14 Shuffle and sort

Ask for a list of names (or start with a fixed list), shuffle it with `random.shuffle()`, print it, then print it sorted alphabetically, sorted by length, and sorted by length in reverse using the `key` argument from Exercise 6.16.

Explain why `random.shuffle()` modifies the list in place while `sorted()` leaves the original list unchanged.

### 10.15 Split your to-do list

Take the basic to-do list from Exercise 9.15 (save, load, add, and remove, with items stored as plain text) and split it into two files. Put the helper functions in a library module with a main guard, and put the main menu loop in a separate file that imports and uses those functions. If you added extra features such as marking items as done, keep them working across the split.

---

## The last exercise

### 10.16 Write something you want

No prompt, no starter code, and no list of requirements. Open an empty file and write a small program that you personally find useful or fun. It could be a tool to track something, a silly generator, a quiz, a game, or a calculator for a hobby you care about.

Keep these habits in mind as you work:

- Start with the smallest version that does anything at all, and get it running before adding features.
- Add one piece at a time and save often.
- When something breaks, read the error message carefully before changing your code.
- If you get stuck, shrink the question from "how do I write this whole program" to "how do I get this one piece working".

---

## Check yourself

Try to do these without looking at your notes:

- Import a standard library module and explain why `import math` is usually better than `from math import *`.
- Explain what `random.seed()` does and the difference between `random.choice()` and `random.sample()`.
- Split a small program into a helper module and a main file in the same folder.
- Explain what `if __name__ == "__main__":` checks and why modules use it.
- Describe what `pip` and a virtual environment are for.

## What comes next

The course continues with classes in Unit 11 and inheritance in Unit 12.

---
title: Unit 05 exercises
sidebar:
  label: Exercises
  order: 2
---

Every exercise in this unit is about handling things that go wrong. Test each program on purpose with bad input, such as letters where a number should go, decimals where a whole number is expected, negative numbers, and pressing Enter with nothing typed. A program that only works on valid input is not finished yet.

---

## Warm-ups

### 5.1 Predict the output

Without running the code yet, write down what this prints:

```python
text = "12"

try:
    number = int(text)
    print("A")
    print(number + 1)
except ValueError:
    print("B")

print("C")
```

Now change the first line to `text = "twelve"` and predict the output again before running both versions to check.

### 5.2 Which error?

For each line below, predict which exception type Python raises, or write `"no error"` if it succeeds. Check each one individually in the Python console.

```python
int("3.5")
float("3.5")
int(" 8 ")
10 / 0
"Score: " + 10
"cat"[3]
int("")
prnt("hello")
int("-5")
```

### 5.3 Two kinds of trouble

Predict the exact output line by line before running it:

```python
for text in "4 0 abc 3".split():
    try:
        print(12 // int(text))
    except ValueError:
        print("not a number")
    except ZeroDivisionError:
        print("cannot divide by zero")

print("done")
```

### 5.4 The `except` that never runs

This program is meant to print a friendly message when the user types something that is not a number, yet typing `abc` still crashes it. Explain why and fix it.

```python
text = input("Number: ")

try:
    number = int(text)
    print(f"Half of that is {number / 2}")
except TypeError:
    print("Please type a number")
```

### 5.5 The hidden typo

Run this program and enter `3`. Even though `3` is a valid whole number, the program says it is not. Find the real bug, then explain how naming the specific exception in `except` would have revealed the problem immediately.

```python
text = input("How many cats? ")

try:
    cats = int(text)
    print(f"That is {catz * 4} legs")
except:
    print("That was not a whole number")
```

### 5.6 Trace the validation loop

Without running the code, trace what happens if the user enters these four inputs in order: `ten`, an empty line (just Enter), `4.0`, and `" 7 "` (with a space on each side). How many times does `"Try again"` print, and what is the final line printed?

```python
attempts = 0

while True:
    text = input("Number: ")
    attempts += 1
    try:
        number = int(text)
        break
    except ValueError:
        print("Try again")

print(f"Got {number} after {attempts} attempts")
```

### 5.7 Two broken loops

Both loops below are meant to keep asking until the user enters a whole number, and each has a different bug. Explain what each one does wrong and fix both. (If one runs forever when you test it, stop it with `Ctrl+C`.)

```python
text = input("Number: ")

while True:
    try:
        number = int(text)
        break
    except ValueError:
        print("Not a whole number")
```

```python
while True:
    text = input("Number: ")
    try:
        number = int(text)
    except ValueError:
        print("Not a whole number")
```

---

## Core

### 5.8 A safe whole number

Ask `"How many minutes did you exercise today?"` and keep asking until the user enters a whole number. Then print it as hours and minutes using `//` and `%`:

```text
How many minutes did you exercise today? an hour
Please type a whole number, like 45.
How many minutes did you exercise today? 135
That is 2 hours and 15 minutes.
```

You do not need to reject negative numbers yet (you will handle that with `raise` in Exercise 5.10).

### 5.9 Sharing sweets

Ask how many sweets there are, and then how many people will share them. Give each question its own validation loop so both values are guaranteed to be whole numbers.

Then calculate how many sweets each person gets and how many are left over using `//` and `%`. Catch `ZeroDivisionError` with `try` and `except` so that entering `0` people prints `"Nobody to share with, so you keep all 25 sweets."` (using the actual number of sweets entered).

```text
How many sweets? 25
How many people? 4
Each person gets 6 sweets, and 1 is left over.
```

### 5.10 Age checker

Ask for an age and keep asking until it is a whole number from `0` to `130`:

- Non-integers will raise `ValueError` from `int()` automatically.
- If the age is below `0`, raise `ValueError("age cannot be negative")`.
- If the age is above `130`, raise `ValueError("nobody has lived that long")`.

Catch all three cases with a single `except ValueError as error:` block and print `Not accepted:` followed by `error`. Once you have a valid age, print how old the user will be in 10 years.

```text
How old are you? -3
Not accepted: age cannot be negative
How old are you? 200
Not accepted: nobody has lived that long
How old are you? 34
In 10 years you will be 44.
```

### 5.11 A menu that does not crash

Display this menu repeatedly until the user chooses `4`:

```text
1. Say hello
2. Roll a dice
3. Count down from 5
4. Quit
```

For option `2`, print `random.randint(1, 6)`. Any input that is not `1`, `2`, `3`, or `4` (such as `abc`, `7`, `0`, or an empty line) should print `"Please choose 1, 2, 3 or 4."` and show the menu again. Use `int()` inside `try`, and use `raise` to reject whole numbers outside `1` to `4`.

### 5.12 Guess the number, properly

Rewrite the number guessing game from Exercise 4.13 using `try`, `except`, and `raise` instead of `.isdigit()`:

- Pick a random integer from `1` to `100` using `random.randint(1, 100)`.
- Ask for guesses repeatedly, printing `"Too low"` or `"Too high"` until the user guesses right, then print how many valid guesses it took.
- If the input is not a whole number (`abc`, `4.5`, or empty), print a helpful message and ask again without counting it as a guess.
- If the input is a whole number outside `1` to `100` (`0`, `-5`, `250`), reject it with `raise ValueError(...)` and ask again without counting it as a guess.

### 5.13 Add up, skip the bad ones

Ask for numbers one at a time (decimals allowed, so use `float()`) until the user types `done`. Skip any entry that is not a valid number, print a message showing the skipped input with `repr(text)` so empty input is visible as `''`, and count both added numbers and skipped entries.

```text
Number, or done to finish: 4
Number, or done to finish: 2.5
Number, or done to finish: four
Skipped 'four', it is not a number.
Number, or done to finish: 
Skipped '', it is not a number.
Number, or done to finish: 10
Number, or done to finish: done
Total: 16.5
Numbers added: 3
Entries skipped: 2
```

### 5.14 Temperature converter

Ask whether the user wants to convert from Celsius (`c`) or Fahrenheit (`f`), accepting uppercase or lowercase and repeating until they give a valid scale.

Then ask for the temperature (decimals allowed) in a validation loop and print the converted value to one decimal place:

- Celsius to Fahrenheit: `celsius * 9 / 5 + 32`
- Fahrenheit to Celsius: `(fahrenheit - 32) * 5 / 9`

Reject any temperature below absolute zero (`-273.15` C or `-459.67` F) using `raise ValueError(...)`.

```text
Convert from C or F? k
Please type C or F.
Convert from C or F? c
Temperature in Celsius: twenty
Not accepted: could not convert string to float: 'twenty'
Temperature in Celsius: -300
Not accepted: that is colder than absolute zero
Temperature in Celsius: 21.5
21.5 C is 70.7 F
```

---

## Stretch

### 5.15 Three tries and then give up

Ask how many tickets the user wants, from `1` to `10`, allowing at most three attempts. If they enter a valid number within three tries, print `"Booked 4 tickets."` (using their number). If all three attempts fail, print `"Too many bad answers. Goodbye."` and stop.

Use a `for attempt in range(3):` loop together with a boolean flag variable (starting at `False` and set to `True` upon valid input) so you know after the loop whether a valid number was received.

### 5.16 Read a time

Ask for a time in 24-hour `hh:mm` format (such as `14:30` or `9:05`) and keep asking until it is valid, then print how many minutes after midnight it is (`14:30` is `870`).

A valid time has:

- Exactly one colon (`text.count(":") == 1`)
- Hours from `0` to `23`
- Minutes from `0` to `59`, written with exactly two digits (`9:05` is valid, `9:5` is not)

Raise a `ValueError` with a clear message for each violation, catch them all with a single `except ValueError as error:`, and print `Not a valid time:` followed by the message. Test with `14:30`, `1430`, `25:00`, `12:60`, `12:5`, `ab:cd`, and `9:05`.

### 5.17 Add up a messy line

Start with this comma-separated string of messy data:

```python
data = "12,abc,7,,3"
```

Iterate over `data.split(",")`, sum every item that can be converted to an integer with `int()`, and skip the rest. Print each skipped item using `repr()` so empty entries are visible, then print the total (`22`) and the skipped count (`2`).

Next, modify the program to read `data` from `input()` and test it with `5, 6 ,x, 7`. Check whether spaces around the numbers cause any trouble.

### 5.18 Check first, or try?

Compare these two snippets for reading a whole number:

```python
text = input("Number: ")

if text.isdigit():
    print(f"Accepted {int(text)}")
else:
    print("Refused")
```

```python
text = input("Number: ")

try:
    print(f"Accepted {int(text)}")
except ValueError:
    print("Refused")
```

Fill in what each version prints for each input, then run both to verify:

| Answer | `.isdigit()` version | `try` version |
| --- | --- | --- |
| `42` | | |
| ` 42 ` (spaces around it) | | |
| `-5` | | |
| `4.5` | | |
| nothing (just Enter) | | |
| `007` | | |

Write a short paragraph answering these questions: where do the two versions disagree, which one would you choose for an age versus a temperature that can be negative, and why is there no `.isdigit()`-style check that works cleanly for `float()`?

---

## Check yourself

Try to do these without looking at your notes:

- Read a traceback and identify the exception type, the message, and the line number.
- Explain what happens to the remaining lines in a `try` block when one line raises an exception.
- Write a `while True` validation loop from scratch that keeps asking until it gets a whole number.
- Explain why `except ValueError:` is much safer than a bare `except:`.
- Use `raise ValueError("...")` to reject a value that `int()` would otherwise accept.
- Give one reason to prefer `try`/`except` over `.isdigit()`.

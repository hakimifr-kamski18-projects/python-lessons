---
title: Unit 05 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 5.1 Predict the output

With `text = "12"`:

```text
A
13
C
```

`int("12")` succeeds, so every line in `try` executes, `except` is skipped, and execution continues to `print("C")`.

With `text = "twelve"`:

```text
B
C
```

`int("twelve")` raises `ValueError` on the first line of `try`, so `print("A")` and `print(number + 1)` are skipped immediately. Python runs `except ValueError:` (printing `B`) and then continues to `print("C")`.

### 5.2 Which error?

| Line | Result |
| --- | --- |
| `int("3.5")` | `ValueError: invalid literal for int() with base 10: '3.5'` |
| `float("3.5")` | No error -> `3.5` |
| `int(" 8 ")` | No error -> `8` |
| `10 / 0` | `ZeroDivisionError: division by zero` |
| `"Score: " + 10` | `TypeError: can only concatenate str (not "int") to str` |
| `"cat"[3]` | `IndexError: string index out of range` |
| `int("")` | `ValueError: invalid literal for int() with base 10: ''` |
| `prnt("hello")` | `NameError: name 'prnt' is not defined` |
| `int("-5")` | No error -> `-5` |

A few details worth remembering: `int("3.5")` does not round or truncate a decimal string (use `float()` first if you expect decimals), `int()` ignores leading and trailing spaces (`int(" 8 ")` works), and `int("-5")` accepts a leading minus sign.

### 5.3 Two kinds of trouble

```text
3
cannot divide by zero
not a number
4
done
```

Each iteration of the `for` loop runs its own `try`/`except`, so an exception on `"0"` (`ZeroDivisionError`) or `"abc"` (`ValueError`) is handled locally and the loop continues on to `"3"`.

### 5.4 The `except` that never runs

`int("abc")` raises a `ValueError`, not a `TypeError`. Because `except TypeError:` does not match `ValueError`, the exception passes right through and crashes the program. Change `TypeError` to `ValueError`:

```python
text = input("Number: ")

try:
    number = int(text)
    print(f"Half of that is {number / 2}")
except ValueError:
    print("Please type a number")
```

Whenever you are unsure which exception type to catch, run the code without `try`/`except` on bad input and read the exact exception name from the last line of the traceback.

### 5.5 The hidden typo

The bug is `catz` instead of `cats`, which raises a `NameError`. The bare `except:` caught that `NameError` and printed `"That was not a whole number"`, hiding the real mistake behind a misleading message.

Changing `except:` to `except ValueError:` lets the `NameError` surface with a traceback pointing directly to `catz`, which makes the typo trivial to spot and fix:

```python
text = input("How many cats? ")

try:
    cats = int(text)
    print(f"That is {cats * 4} legs")
except ValueError:
    print("That was not a whole number")
```

### 5.6 Trace the validation loop

`"Try again"` prints **3 times**, and the final line is `Got 7 after 4 attempts`.

```text
Attempt 1: text = "ten" -> ValueError -> prints "Try again"
Attempt 2: text = ""    -> ValueError -> prints "Try again"
Attempt 3: text = "4.0" -> ValueError -> prints "Try again"
Attempt 4: text = " 7 " -> int(" 7 ") = 7 -> break
```

`"4.0"` fails because `int()` rejects strings containing a decimal point even when the fractional part is zero, while `" 7 "` succeeds because `int()` ignores surrounding spaces.

### 5.7 Two broken loops

In the first snippet, `input()` is placed **above** `while True`. If the first entry is invalid, the loop re-tests the same invalid `text` forever without ever prompting again. Move `input()` inside the loop.

In the second snippet, there is no `break` inside `try`, so even a valid number never exits the loop. Add `break` right after `number = int(text)`.

Both bugs lead to the same corrected validation loop:

```python
while True:
    text = input("Number: ")
    try:
        number = int(text)
        break
    except ValueError:
        print("Not a whole number")
```

---

## Core

### 5.8 A safe whole number

```python
while True:
    text = input("How many minutes did you exercise today? ")
    try:
        minutes = int(text)
        break
    except ValueError:
        print("Please type a whole number, like 45.")

hours = minutes // 60
left = minutes % 60

print(f"That is {hours} hours and {left} minutes.")
```

Notice that the division and `print()` happen **after** the loop, not inside `try`. Once the loop exits through `break`, `minutes` is guaranteed to be an `int`, so the arithmetic afterward cannot fail with a `ValueError`.

### 5.9 Sharing sweets

```python
while True:
    text = input("How many sweets? ")
    try:
        sweets = int(text)
        break
    except ValueError:
        print("Please type a whole number.")

while True:
    text = input("How many people? ")
    try:
        people = int(text)
        break
    except ValueError:
        print("Please type a whole number.")

try:
    each = sweets // people
    left = sweets % people
    print(f"Each person gets {each} sweets, and {left} is left over.")
except ZeroDivisionError:
    print(f"Nobody to share with, so you keep all {sweets} sweets.")
```

Each `try` block is small and catches only the specific exception it can actually raise (`ValueError` for the two conversions, `ZeroDivisionError` for the division). In Unit 07 you will see how to turn the repeated validation loop into a reusable function.

### 5.10 Age checker

```python
while True:
    text = input("How old are you? ")
    try:
        age = int(text)
        if age < 0:
            raise ValueError("age cannot be negative")
        if age > 130:
            raise ValueError("nobody has lived that long")
        break
    except ValueError as error:
        print(f"Not accepted: {error}")

print(f"In 10 years you will be {age + 10}.")
```

Raising `ValueError` skips `break` and jumps to the same `except ValueError as error:` handler that catches bad `int()` conversions. If you want a single friendly message for every failure (including non-numeric input like `"abc"`), omit `as error` and print a fixed prompt like `"Please type a whole number from 0 to 130."`.

### 5.11 A menu that does not crash

```python
import random

while True:
    print("-----")
    print("1. Say hello")
    print("2. Roll a dice")
    print("3. Count down from 5")
    print("4. Quit")

    try:
        choice = int(input("Your choice: "))
        if choice < 1 or choice > 4:
            raise ValueError("that is not on the menu")
    except ValueError:
        print("Please choose 1, 2, 3 or 4.")
        continue

    if choice == 1:
        print("Hello!")
    elif choice == 2:
        print(f"You rolled a {random.randint(1, 6)}")
    elif choice == 3:
        for number in range(5, 0, -1):
            print(number)
    else:
        print("Goodbye")
        break
```

Because the `while True` loop drives the menu itself, invalid entries use `continue` to redisplay the menu, while `break` exits only when `choice == 4`. Since `choice` is guaranteed to be `1`, `2`, `3`, or `4` past the `try`/`except`, the final `else` branch can only mean `4`.

### 5.12 Guess the number, properly

Single-message version using `raise`:

```python
import random

secret = random.randint(1, 100)
guesses = 0

while True:
    text = input("Guess a number from 1 to 100: ")

    try:
        guess = int(text)
        if guess < 1 or guess > 100:
            raise ValueError("the guess is outside 1 to 100")
    except ValueError:
        print("Please type a whole number from 1 to 100.")
        continue

    guesses += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You took {guesses} guesses.")
        break
```

If you want separate messages for non-integers versus out-of-range integers, keep the range check right after the `try`/`except`:

```python
import random

secret = random.randint(1, 100)
guesses = 0

while True:
    text = input("Guess a number from 1 to 100: ")

    try:
        guess = int(text)
    except ValueError:
        print("That is not a whole number.")
        continue

    if guess < 1 or guess > 100:
        print("Please guess from 1 to 100.")
        continue

    guesses += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You took {guesses} guesses.")
        break
```

In both versions, `continue` jumps back to the top of the loop before `guesses += 1`, so invalid entries never count as guesses.

### 5.13 Add up, skip the bad ones

```python
total = 0
added = 0
skipped = 0

while True:
    text = input("Number, or done to finish: ")

    if text.strip().lower() == "done":
        break

    try:
        number = float(text)
    except ValueError:
        print(f"Skipped {repr(text)}, it is not a number.")
        skipped += 1
        continue

    total += number
    added += 1

print(f"Total: {total}")
print(f"Numbers added: {added}")
print(f"Entries skipped: {skipped}")
```

Checking for `"done"` before `float(text)` is essential; otherwise `float("done")` would raise `ValueError` and count `"done"` as a skipped entry instead of stopping the loop. Using `repr(text)` displays quotes around the string so an empty entry prints clearly as `''`.

### 5.14 Temperature converter

```python
while True:
    scale = input("Convert from C or F? ").strip().upper()
    if scale in ["C", "F"]:
        break
    print("Please type C or F.")

if scale == "C":
    name = "Celsius"
    lowest = -273.15
else:
    name = "Fahrenheit"
    lowest = -459.67

while True:
    text = input(f"Temperature in {name}: ")
    try:
        temperature = float(text)
        if temperature < lowest:
            raise ValueError("that is colder than absolute zero")
        break
    except ValueError as error:
        print(f"Not accepted: {error}")

if scale == "C":
    result = temperature * 9 / 5 + 32
    print(f"{temperature} C is {result:.1f} F")
else:
    result = (temperature - 32) * 5 / 9
    print(f"{temperature} F is {result:.1f} C")
```

Notice that the first validation loop does not need `try`/`except` because `.strip().upper()` and `in ["C", "F"]` cannot raise an exception. Setting `name` and `lowest` before the second loop lets one temperature validation loop handle both Celsius and Fahrenheit.

---

## Stretch

### 5.15 Three tries and then give up

```python
booked = False

for attempt in range(3):
    text = input("How many tickets (1 to 10)? ")
    try:
        tickets = int(text)
        if tickets < 1 or tickets > 10:
            raise ValueError("tickets must be from 1 to 10")
        booked = True
        break
    except ValueError:
        print("Please type a whole number from 1 to 10.")

if booked:
    print(f"Booked {tickets} tickets.")
else:
    print("Too many bad answers. Goodbye.")
```

Using `for attempt in range(3):` caps the loop at three tries, and `booked` distinguishes exiting early via `break` (valid input) from exhausting all three iterations. Checking `tickets` directly after the loop would fail with a `NameError` if all three entries failed `int()`, or hold a rejected value like `12` if the user entered an out-of-range integer.

### 5.16 Read a time

```python
while True:
    text = input("Time (hh:mm): ").strip()
    try:
        if text.count(":") != 1:
            raise ValueError("use one colon, like 14:30")
        parts = text.split(":")
        hours = int(parts[0])
        minutes = int(parts[1])
        if len(parts[1]) != 2:
            raise ValueError("minutes need two digits, like 9:05")
        if hours < 0 or hours > 23:
            raise ValueError("hours must be from 0 to 23")
        if minutes < 0 or minutes > 59:
            raise ValueError("minutes must be from 0 to 59")
        break
    except ValueError as error:
        print(f"Not a valid time: {error}")

total = hours * 60 + minutes
print(f"That is {total} minutes after midnight.")
```

Checking `text.count(":") != 1` first guarantees that `text.split(":")` always produces exactly two pieces, preventing an `IndexError` on `parts[1]`. Notice also that `int("05")` evaluates to `5` cleanly, so leading zeros in minutes like `9:05` work automatically.

### 5.17 Add up a messy line

With the fixed test string:

```python
data = "12,abc,7,,3"

total = 0
skipped = 0

for item in data.split(","):
    try:
        total += int(item)
    except ValueError:
        print(f"Skipped {repr(item)}")
        skipped += 1

print(f"Total: {total}")
print(f"Skipped: {skipped}")
```

`data.split(",")` produces `['12', 'abc', '7', '', '3']`. The two consecutive commas produce an empty string `''`, which fails `int("")` and prints as `Skipped ''`.

When you replace the first line with `data = input("Numbers with commas between them: ")` and enter `5, 6 ,x, 7`, the spaces around `6` and `7` cause no problem at all because `int()` ignores leading and trailing whitespace, giving a total of `18` and `1` skipped item (`'x'`).

### 5.18 Check first, or try?

| Answer | `.isdigit()` version | `try` version |
| --- | --- | --- |
| `42` | Accepted 42 | Accepted 42 |
| ` 42 ` (spaces around it) | Refused | Accepted 42 |
| `-5` | Refused | Accepted -5 |
| `4.5` | Refused | Refused |
| nothing (just Enter) | Refused | Refused |
| `007` | Accepted 7 | Accepted 7 |

The two versions disagree on `" 42 "` and `"-5"`, because `.isdigit()` requires every character to be a digit while `int()` ignores outer whitespace and allows a leading minus sign. For an age (which is never negative), either approach works once you strip spaces, though `try` is still cleaner. For a temperature that can be below zero, `try` is clearly better because `.isdigit()` rejects all negative numbers. For `float()`, a valid number can include spaces, a minus sign, and a decimal point (or even scientific notation like `1e3`), so no single string method can check it reliably.

As an extra quirk, `"²".isdigit()` returns `True` in Python even though `int("²")` raises `ValueError`. Using `try`/`except` asks `int()` or `float()` directly, so the validation and the conversion can never disagree.

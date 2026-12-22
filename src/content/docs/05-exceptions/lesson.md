---
title: Unit 05 — Exceptions
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`what_went_wrong.py`](/code/05-exceptions/what_went_wrong.py), [`try_except.py`](/code/05-exceptions/try_except.py), [`validation_loop.py`](/code/05-exceptions/validation_loop.py), [`raise_demo.py`](/code/05-exceptions/raise_demo.py)

**Prerequisites:** Unit 04 (`while True`, `break`, `continue`, and the number guessing game from Exercise 4.13).

Up until now, whenever a user typed `"abc"` at a prompt expecting a number, your program crashed with a red error message. In Exercise 4.13 you worked around that with `.isdigit()`, which helped with letters but still rejected valid integers like `"-5"`. In this unit you will learn how Python actually signals runtime errors through **exceptions**, how to catch and recover from them with `try` and `except`, and how to reject invalid values yourself with `raise`.

## 1. What an exception is

When a line of Python cannot do what you asked while the program is running, Python **raises** an **exception**. If nothing in your code handles that exception, Python stops the program and prints a **traceback**:

```text
Pick a number: abc
Traceback (most recent call last):
  File "/home/ada/python/pick.py", line 1, in <module>
    number = int(input("Pick a number: "))
ValueError: invalid literal for int() with base 10: 'abc'
```

Read a traceback from the bottom up. The final line has two parts separated by a colon: the **exception type** (`ValueError`) on the left, and a descriptive message on the right. Immediately above it is the line of code that failed, and above that is the file path and line number.

Open [`what_went_wrong.py`](/code/05-exceptions/what_went_wrong.py) to test the common exception types you have already met in earlier units:

| Expression | Exception type | What went wrong |
| --- | --- | --- |
| `int("abc")` | `ValueError` | Right type (`str`), but the contents cannot be parsed as an integer |
| `int("")` | `ValueError` | Empty string (happens when the user presses Enter without typing) |
| `10 / 0` | `ZeroDivisionError` | Dividing by zero |
| `"Score: " + 10` | `TypeError` | Operation applied to incompatible types |
| `print(totle)` | `NameError` | Variable or function name is not defined (usually a typo) |
| `"cat"[3]` | `IndexError` | Index is outside the bounds of the sequence |

Notice that `int("")` raises a `ValueError` too. Simply pressing Enter at an `input()` prompt returns an empty string `""`, which is one of the most frequent causes of crashes in beginner programs.

### Why `SyntaxError` is different

If you have a syntax mistake in your file, such as `if 5 > 3` with a missing colon, Python raises a `SyntaxError` before running **any** line of the file (even a `print()` on line 1 will not run). Because Python parses the whole file before executing it, `try` and `except` can never catch a `SyntaxError` in the same file. You always fix syntax errors directly in your code.

## 2. Catching exceptions with `try` and `except`

To handle an exception instead of letting the program crash, place the code that might fail inside a `try` block and write your recovery code inside an `except` block. Open [`try_except.py`](/code/05-exceptions/try_except.py) to run this example:

```python
text = input("Type a whole number: ")

try:
    number = int(text)
    print("The conversion worked.")
    print(f"Double that is {number * 2}")
except ValueError:
    print("That was not a whole number.")

print("The program carries on here either way.")
```

Trace what happens for both valid and invalid input:

- **Input `"21"`:** `int("21")` succeeds (`number` becomes `21`), both `print()` lines inside `try` run, the `except` block is skipped, and the final `print()` runs.
- **Input `"abc"`:** `int("abc")` raises `ValueError`. Python immediately skips the rest of the `try` block (neither `"The conversion worked."` nor `"Double that..."` runs), jumps straight into `except ValueError:`, prints `"That was not a whole number."`, and then continues normally with the final `print()`.

Keep two rules about control flow in mind:

1. As soon as any line inside `try` raises an exception, the remaining lines in that `try` block are skipped.
2. Once the `except` block finishes, the program resumes normally on the first line after the `try`/`except` structure.

## 3. Catch only the exception you expect

An `except ValueError:` block catches **only** `ValueError`. Any other exception still propagates out and stops the program:

```python
text = input("Share 100 sweets between how many people? ")

try:
    people = int(text)
    print(f"Each person gets {100 // people}")
except ValueError:
    print("That was not a whole number.")
```

If you enter `"0"`, `int("0")` succeeds, and then `100 // 0` raises `ZeroDivisionError`. Because `except ValueError:` does not match `ZeroDivisionError`, the program crashes with a traceback showing the exact problem. That is a good thing: an `except` clause should represent an error you specifically anticipated and know how to handle.

### Avoid a bare `except:`

Python allows writing `except:` without naming an exception type, which catches **every** exception. Resist the temptation to do this. Look at what happens when there is a typo (`catz` instead of `cats`) inside a bare `except:`:

```python
text = input("How many cats? ")

try:
    cats = int(text)
    print(f"That is {catz * 4} legs")
except:
    print("That was not a whole number")
```

If the user types `3`, `catz` raises a `NameError`, and the bare `except:` swallows it and prints `"That was not a whole number"`. Your own bug is now disguised as bad user input. Worse still, a bare `except:` inside a `while True:` loop even catches `KeyboardInterrupt` (the exception sent when you press `Ctrl+C`), making the program refuse to stop. Always name the specific exception you expect.

### Handling multiple exception types

If a `try` block can fail in more than one expected way, you have two clean options.

Use separate `except` blocks when each error needs its own message. Python checks them top to bottom and runs only the first match:

```python
text = input("Share 100 sweets between how many people? ")

try:
    people = int(text)
    print(f"Each person gets {100 // people}")
except ValueError:
    print("That was not a whole number.")
except ZeroDivisionError:
    print("Nobody to share with.")
```

Or group multiple exception types in parentheses when the same message fits both:

```python
try:
    people = int(text)
    print(f"Each person gets {100 // people}")
except (ValueError, ZeroDivisionError):
    print("Please type a whole number bigger than 0.")
```

### Keep `try` blocks small

Put only the line that can fail, along with lines that only make sense if it succeeded, inside `try`. Wrapping an entire 40-line program in a single `try` makes it much harder to tell which line failed and why.

Also watch out for two small pitfalls:

- **Variables created inside `try`:** If `number = int(text)` fails outside a loop and you try to use `number` after the `try`/`except` block, Python raises `NameError` because `number` was never assigned.
- **Misspelled exception names:** Writing `except Valueerror:` (lowercase `e`) does not cause an error when input is valid, because Python only evaluates the `except` line when an exception actually occurs. When input is invalid, Python raises a `NameError` on the `except` line itself.

## 4. The validation loop

Combining `while True` and `break` from Unit 04 with `try` and `except` gives you a **validation loop**, which keeps asking until the user enters valid input. Open [`validation_loop.py`](/code/05-exceptions/validation_loop.py) to try it:

```python
while True:
    text = input("How old are you? ")
    try:
        age = int(text)
        break
    except ValueError:
        print("Please type a whole number, like 25.")

print(f"Next year you will be {age + 1}.")
```

Trace it with `"abc"`, `""`, and `"30"`:

```text
Pass 1: text = "abc" -> int() fails -> break skipped -> prints message -> repeats
Pass 2: text = ""    -> int() fails -> break skipped -> prints message -> repeats
Pass 3: text = "30"  -> int() gives 30 -> break runs -> exits loop
After loop: prints "Next year you will be 31."
```

Because `break` sits immediately after `int(text)` inside the `try` block, the only way to leave the loop is after `int(text)` succeeds. That guarantees `age` holds a valid integer on every line after the loop.

Watch out for the two most common validation-loop bugs: putting `input()` **above** `while True` (which loops forever checking the same invalid string without asking again), and forgetting `break` (which keeps asking even after the user types a valid number).

### Using `continue` inside a larger loop

Sometimes `try`/`except` lives inside a loop that already has its own job, like the number guessing game from Exercise 4.13. In that case, use `continue` inside `except` so bad input skips the rest of the iteration without counting as an attempt, while `break` stays reserved for winning the game:

```python
import random

secret = random.randint(1, 100)
attempts = 0

while True:
    text = input("Guess a number between 1 and 100: ")

    try:
        guess = int(text)
    except ValueError:
        print("That is not a whole number, try again.")
        continue

    attempts += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You took {attempts} attempts")
        break
```

Notice that typing `"-5"` is now properly parsed as an integer instead of being rejected by `.isdigit()`.

## 5. Inspecting the error message with `as`

You can bind the caught exception object to a variable using `as` so you can inspect Python's message:

```python
text = input("Type a decimal number: ")

try:
    value = float(text)
    print(f"Half of that is {value / 2}")
except ValueError as error:
    print("Python says:", error)
```

If you enter `"1,5"` (using a comma instead of a dot, since Python always expects `.` for decimals), this prints:

```text
Python says: could not convert string to float: '1,5'
```

Inspecting `error` is helpful while debugging, though for everyday users you will usually write a friendlier message of your own rather than showing technical text like `"invalid literal for int() with base 10"`.

## 6. `else` and `finally`

A `try` statement can optionally include two additional clauses:

```python
text = input("One more whole number: ")

try:
    number = int(text)
except ValueError:
    print("Not a whole number.")
else:
    print(f"Success! You typed {number}.")
finally:
    print("This line runs every time, error or not.")
```

- `else` runs **only** if the `try` block completed with no exception. It is useful for code that depends on the `try` succeeding without widening the `try` block itself.
- `finally` runs **every time**, whether an exception occurred or not. It is used for cleanup tasks (though for files, Python's `with` statement in Unit 09 handles cleanup automatically).

You do not need `else` or `finally` often yet, so it is enough to recognize them when you see them.

## 7. Raising your own exceptions with `raise`

`int()` rejects `"abc"`, but it happily accepts `-5` or `999` as an age because those are valid integers. When a value has the right type but makes no sense for your program's rules, you can reject it yourself with `raise`.

Open [`raise_demo.py`](/code/05-exceptions/raise_demo.py) to run these examples:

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

print(f"In ten years you will be {age + 10}.")
```

`ValueError` is the standard exception type for "right type, invalid value." When `raise ValueError(...)` runs, Python skips the `break` and jumps straight to the same `except ValueError` block that handles invalid `int()` conversions, so one `except` handles all three failure cases cleanly.

## 8. Checking first versus trying (`isdigit()` vs. `try`)

Compare checking a string with `.isdigit()` against simply trying `int()` inside `try`/`except`:

| Input | `text.isdigit()` | `int(text)` succeeds? |
| --- | --- | --- |
| `"42"` | `True` | Yes (`42`) |
| `" 42 "` | `False` | Yes (`42`) |
| `"-5"` | `False` | Yes (`-5`) |
| `"4.5"` | `False` | No (`ValueError`) |
| `""` | `False` | No (`ValueError`) |
| `"abc"` | `False` | No (`ValueError`) |

They disagree on `" 42 "` and `"-5"` because `int()` ignores surrounding whitespace and accepts a leading minus sign, while `.isdigit()` requires every single character to be a digit. And for `float()`, there is no single string method that accurately checks whether a string is a valid decimal number.

In Python, trying the conversion and catching `ValueError` is the standard approach because it asks `int()` or `float()` directly, so your check and your conversion can never disagree.

## 9. Putting it together

Here is a tip calculator that validates every input using `try`, `except`, and `raise`, so no bad input can crash it:

```python
print("Tip calculator")

while True:
    text = input("Bill amount: ")
    try:
        bill = float(text)
        if bill <= 0:
            raise ValueError("the bill must be more than 0")
        break
    except ValueError:
        print("Please type an amount bigger than 0, like 42.50")

while True:
    text = input("Tip in percent (0 to 30): ")
    try:
        percent = int(text)
        if percent < 0 or percent > 30:
            raise ValueError("the tip must be from 0 to 30 percent")
        break
    except ValueError:
        print("Please type a whole number from 0 to 30")

while True:
    text = input("How many people are paying? ")
    try:
        people = int(text)
        if people < 1:
            raise ValueError("at least one person has to pay")
        break
    except ValueError:
        print("Please type a whole number, 1 or more")

tip = bill * percent / 100
total = bill + tip
each = total / people

print(f"Tip: {tip:.2f}")
print(f"Total: {total:.2f}")
print(f"Each person pays: {each:.2f}")
```

Notice two things here. First, refusing `people < 1` during input validation guarantees that `total / people` can never raise a `ZeroDivisionError`. Second, the three validation loops look almost identical. In Unit 07 you will learn how to wrap repeated logic like this into a reusable function so you only have to write it once.

Try extending this program before moving to the exercises: let the user pick a tip from a fixed menu (`10`, `15`, or `20`), show each person's share before the tip, or wrap the whole program in a loop that asks whether to calculate another bill.

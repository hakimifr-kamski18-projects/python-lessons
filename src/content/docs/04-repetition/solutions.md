---
title: Unit 04 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 4.1 What does `range()` give?

```python
list(range(3))          # [0, 1, 2]
list(range(1, 4))       # [1, 2, 3]
list(range(0, 10, 3))   # [0, 3, 6, 9]
list(range(5, 0, -1))   # [5, 4, 3, 2, 1]
list(range(2, 2))       # []
```

`range(2, 2)` is empty rather than an error: starting at `2` and stopping before `2` leaves nothing in between. A `for` loop over an empty range simply runs zero times without complaining, which is worth remembering when a loop unexpectedly prints nothing.

### 4.2 Trace this loop

`range(1, 4)` yields `1`, `2`, and `3`:

```text
i = 1 -> total = 0 + 1 * 2 = 2
i = 2 -> total = 2 + 2 * 2 = 6
i = 3 -> total = 6 + 3 * 2 = 12
```

The program prints `12`. Because multiplication has higher precedence than addition, `i * 2` is evaluated before adding it to `total` (if you got `22`, you were mentally computing `(total + i) * 2`).

### 4.3 Find the infinite loop

`count = count + 1` increases `count` away from `1` instead of decreasing it toward `0`, so `count >= 1` stays `True` forever. Decrement `count` instead:

```python
count = 5

while count >= 1:
    print(count)
    count = count - 1
```

Because the number of iterations is known in advance, a `for` loop is even cleaner here:

```python
for count in range(5, 0, -1):
    print(count)
```

### 4.4 Predict `break` and `continue`

It prints `1`, `2`, `4`, `5`.

```text
i = 1 -> prints 1
i = 2 -> prints 2
i = 3 -> continue skips the rest of this iteration (does not print 3)
i = 4 -> prints 4
i = 5 -> prints 5
i = 6 -> break exits the loop immediately (6 and 7 are never printed)
```

### 4.5 How many times?

- `range(10)` -> **10 times** (`0` through `9`)
- `range(1, 10)` -> **9 times** (`1` through `9`)
- `range(0, 10, 2)` -> **5 times** (`0, 2, 4, 6, 8`)
- `range(5, 0, -1)` -> **5 times** (`5, 4, 3, 2, 1`)

When `step` is `1`, the number of iterations is always `stop - start` (for `range(1, 10)`, `10 - 1 = 9`).

---

## Core

### 4.6 Countdown

Using `for` and `range()`:

```python
number = int(input("Start from: "))

for i in range(number, 0, -1):
    print(i)

print("Lift off!")
```

`range(number, 0, -1)` stops before `0`, so `1` is the last number printed. Using `-1` as the stop value (`range(number, -1, -1)`) would also print `0`.

The equivalent `while` loop:

```python
number = int(input("Start from: "))

while number > 0:
    print(number)
    number -= 1

print("Lift off!")
```

### 4.7 Times table

```python
number = int(input("Number: "))

for i in range(1, 13):
    print(f"{number} x {i} = {number * i}")
```

`range(1, 13)` produces `1` through `12` because the stop value `13` is excluded.

### 4.8 Sum and average

```python
how_many = int(input("How many numbers? "))

total = 0
for i in range(how_many):
    number = float(input(f"Number {i + 1}: "))
    total += number

if how_many > 0:
    average = total / how_many
    print(f"Total: {total:.2f}")
    print(f"Average: {average:.2f}")
else:
    print("No numbers were entered")
```

Guarding the division with `if how_many > 0:` prevents a `ZeroDivisionError` when the user enters `0`, and using `float()` lets the user enter decimals as well as whole numbers.

### 4.9 Count the vowels

```python
sentence = input("Sentence: ").strip().lower()

count = 0
for letter in sentence:
    if letter in "aeiou":
        count += 1

print(f"There are {count} vowels")
```

Normalizing the input with `.lower()` handles uppercase and lowercase vowels in one step. Checking `if letter in "aeiouAEIOU":` without `.lower()` is also completely valid.

### 4.10 FizzBuzz

```python
for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
```

The combined check `number % 3 == 0 and number % 5 == 0` must come first. If `number % 3 == 0` came first, multiples of `15` (like `15`, `30`, `45`) would match the `Fizz` branch and never reach `FizzBuzz`.

### 4.11 Star triangle and pyramid

Left-aligned triangle:

```python
rows = int(input("Rows: "))

for row in range(1, rows + 1):
    print("*" * row)
```

Right-aligned version:

```python
rows = int(input("Rows: "))

for row in range(1, rows + 1):
    spaces = " " * (rows - row)
    stars = "*" * row
    print(spaces + stars)
```

For `rows = 5`, row `1` has `5 - 1 = 4` spaces and `1` star, and row `5` has `5 - 5 = 0` spaces and `5` stars.

### 4.12 Multiplication table grid

```python
size = 5

for row in range(1, size + 1):
    for column in range(1, size + 1):
        print(f"{row * column:3}", end="")
    print()
```

`{row * column:3}` right-aligns each number inside a 3-character column so single-digit and double-digit products line up neatly. `end=""` keeps every product in a row on the same line, and the bare `print()` after the inner loop finishes moves to the next row.

### 4.13 Guess the number

```python
import random

secret = random.randint(1, 100)
attempts = 0

while True:
    text = input("Guess a number between 1 and 100: ").strip()

    if not text.isdigit():
        print("That is not a number, try again")
        continue

    guess = int(text)
    attempts += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You took {attempts} attempts")
        break
```

When `text.isdigit()` is `False`, `continue` jumps straight back to the top of the `while` loop so `int(text)` is never called and `attempts` is not incremented.

Note one limitation of `.isdigit()`: it returns `False` for negative numbers like `"-5"` because `"-"` is not a digit. In Unit 05 you will replace `.isdigit()` with `try`/`except ValueError`, which handles every valid integer automatically.

### 4.14 Sum of digits

Iterating over the string:

```python
text = input("Number: ").strip()

total = 0
for digit in text:
    total += int(digit)

print(total)
```

Using arithmetic in a `while` loop:

```python
number = int(input("Number: ").strip())

total = 0
while number > 0:
    total += number % 10
    number //= 10

print(total)
```

Trace the arithmetic version for `472`:

```text
number = 472 -> 472 % 10 = 2 (total = 2),  472 // 10 = 47
number = 47  ->  47 % 10 = 7 (total = 9),   47 // 10 = 4
number = 4   ->   4 % 10 = 4 (total = 13),   4 // 10 = 0
number = 0   -> loop ends
```

`% 10` extracts the rightmost digit and `// 10` drops it, peeling the number apart one digit per iteration.

---

## Stretch

### 4.15 Prime check

Straightforward version:

```python
number = int(input("Number: "))

if number < 2:
    is_prime = False
else:
    is_prime = True
    for divisor in range(2, number):
        if number % divisor == 0:
            is_prime = False
            break

if is_prime:
    print(f"{number} is prime")
else:
    print(f"{number} is not prime")
```

Checking `number < 2` handles `0`, `1`, and negative numbers, none of which are prime. Calling `break` stops the loop as soon as a single divisor is found.

Faster version using the square root bound:

```python
for divisor in range(2, int(number ** 0.5) + 1):
```

If `number` can be factored as `a * b`, at least one of `a` or `b` must be less than or equal to the square root of `number`. That means if you find no divisors up to `int(number ** 0.5)`, no larger divisor can exist either. For `97`, this cuts the work from 95 checks down to 8.

### 4.16 Factorial

```python
number = int(input("Number: "))

result = 1

for i in range(1, number + 1):
    result *= i

print(f"{number}! = {result}")
```

Because you are multiplying rather than adding, the accumulator must start at `1` instead of `0` (starting at `0` would keep the product at `0` forever). When `number` is `0`, `range(1, 1)` is empty, so the loop runs zero times and `result` stays `1`, which matches `0! = 1`.

For `20`, the result is `2432902008176640000`, and `2 ** 100` is `1267650600228229401496703205376`. Python computes both with exact precision.

### 4.17 Fibonacci

Using a temporary variable:

```python
a = 1
b = 1

for i in range(20):
    print(a)
    next_value = a + b
    a = b
    b = next_value
```

Computing `next_value = a + b` before updating `a = b` prevents overwriting the old value of `a` before it is used.

Python also allows updating both variables on one line with tuple unpacking, because the entire right-hand side is evaluated before either assignment happens:

```python
a = 1
b = 1

for i in range(20):
    print(a)
    a, b = b, a + b
```

### 4.18 Collatz

```python
number = int(input("Start: "))

steps = 0
print(number)

while number != 1:
    if number % 2 == 0:
        number //= 2
    else:
        number = number * 3 + 1

    print(number)
    steps += 1

print(f"Took {steps} steps")
```

For `6`, the sequence `6, 3, 10, 5, 16, 8, 4, 2, 1` prints 9 numbers and takes `8` steps (each step is one transition from a number to the next). Using `//=` rather than `/=` keeps `number` as an integer instead of turning it into a float.

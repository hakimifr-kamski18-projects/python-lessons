---
title: Unit 01 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 1.1 Predict the output

```python
a = 5
b = 2
print(a + b)    # 7
print(a - b)    # 3
print(a * b)    # 10
print(a / b)    # 2.5  (regular division always produces a float)
print(a // b)   # 2    (how many whole times 2 fits into 5)
print(a % b)    # 1    (the remainder left over)
print(a ** b)   # 25   (5 to the power of 2)
```

Notice how floor division and modulo fit together: `5 == 2 * 2 + 1`.

### 1.2 Predict the output, part two

It prints `25`.

Tracing line by line: `x` starts as `10`, then `x = 20` replaces `10` completely because a variable only holds one value at a time. On the next line, `x = x + 5` reads the current value (`20`), adds `5` to produce `25`, and stores `25` back into `x`.

If you predicted `35`, you added all three numbers together instead of replacing `10` with `20`. If you predicted `15`, you skipped the middle reassignment.

### 1.3 What is the type?

| Value | Type | Why |
| --- | --- | --- |
| `42` | `int` | Whole number with no decimal point |
| `42.0` | `float` | Has a decimal point, even though its value is whole |
| `"42"` | `str` | Enclosed in quotes, so it is text rather than a number |
| `"hello"` | `str` | Enclosed in quotes |
| `True` | `bool` | Capitalised boolean value |
| `7 / 2` | `float` | Regular division (`/`) always returns a `float` |

Even an exact division like `4 / 2` returns `2.0` (a `float`), not `2`.

---

## Core

### 1.4 Age in the year 2100

```python
birth_year = 1990
age_in_2100 = 2100 - birth_year

print(f"In 2100 I will be {age_in_2100} years old.")
```

Using an f-string avoids the `TypeError` you would get from trying to concatenate a string and an integer with `+`. If you did use `+`, you would have to convert the number manually with `str(age_in_2100)`, which is much noisier to read.

### 1.5 Temperature conversion

```python
celsius = 37
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}C is {fahrenheit:.1f}F")
```

For `37`, this prints `37C is 98.6F`.

Because `*` and `/` have higher precedence than `+`, Python evaluates `celsius * 9 / 5` from left to right first and adds `32` last. If you accidentally wrote `celsius * 9 / (5 + 32)`, you would get `9.0` instead of `98.6`.

### 1.6 Split a bill

```python
bill = 187.50
tip_rate = 12

tip = bill * tip_rate / 100
total = bill + tip
each = total / 3

print(f"Bill: {bill:.2f}")
print(f"Tip: {tip:.2f}")
print(f"Total: {total:.2f}")
print(f"Each person pays {each:.2f}")
```

Output:

```text
Bill: 187.50
Tip: 22.50
Total: 210.00
Each person pays 70.00
```

In `bill * tip_rate / 100`, multiplication and division share the same precedence and run left to right, so it produces the same result as `bill * (tip_rate / 100)`. Storing `tip_rate = 0.12` and computing `bill * tip_rate` is equally valid.

### 1.7 Seconds into hours and minutes

```python
total_seconds = 7385

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print(f"{hours} hours, {minutes} minutes, {seconds} seconds")
```

Output: `2 hours, 3 minutes, 5 seconds`.

Step by step:

1. One hour is `3600` seconds, so `7385 // 3600` gives `2` whole hours.
2. `7385 % 3600` gives the `185` leftover seconds after removing those 2 hours.
3. One minute is `60` seconds, so `185 // 60` gives `3` whole minutes.
4. `total_seconds % 60` (or `185 % 60`) gives the `5` remaining seconds.

You could also write `minutes = (total_seconds // 60) % 60`, which first converts the total into minutes and then takes the remainder after removing full 60-minute hours. Both approaches give the exact same result.

### 1.8 Swap two variables

Using a temporary variable:

```python
a = "first"
b = "second"

temp = a
a = b
b = temp

print(a)   # second
print(b)   # first
```

If you tried writing `a = b` followed by `b = a` without `temp`, the first line would overwrite `"first"` before you saved it, leaving both `a` and `b` holding `"second"`. Storing `a` in `temp` first preserves the original value until `b` is ready for it.

Python's one-line swap:

```python
a = "first"
b = "second"

a, b = b, a

print(a)   # second
print(b)   # first
```

Python evaluates the entire right-hand side (`b, a`) before binding the names on the left, so neither value is lost during the swap.

### 1.9 Broken code

The three mistakes in the original snippet are:

1. **`Item price` contains a space.** Variable names cannot have spaces, so Python raises a `SyntaxError`. Use an underscore instead: `item_price`.
2. **`Quantity` is capitalised differently from `quantity`.** Python is case-sensitive, so `Quantity` raises a `NameError`. Change it to `quantity`.
3. **The f-string is missing its closing brace and quote.** `f"Total: {total)` has a `)` where `}"` should be, causing a `SyntaxError`. It should be `f"Total: {total}"`.

Fixed version:

```python
item_price = 12.50
quantity = 4
total = item_price * quantity
print(f"Total: {total}")
```

This prints `Total: 50.0` (or `Total: 50.00` if you format it as `{total:.2f}`). Notice that Python reports the syntax errors first and refuses to run the file until both of them are fixed; only then does the runtime `NameError` for `Quantity` appear.

---

## Stretch

### 1.10 Pizza maths

```python
small_radius = 10
large_radius = 15
price = 12

small_area = 3.14159 * small_radius ** 2
large_area = 3.14159 * large_radius ** 2

print(f"Small: {small_area:.2f} square units, {small_area / price:.2f} per dollar")
print(f"Large: {large_area:.2f} square units, {large_area / price:.2f} per dollar")
print("The large gives more area per dollar.")
```

Output:

```text
Small: 314.16 square units, 26.18 per dollar
Large: 706.86 square units, 58.90 per dollar
The large gives more area per dollar.
```

Because `**` has higher precedence than `*`, `3.14159 * small_radius ** 2` squares only the radius before multiplying by pi. Wrapping the multiplication in parentheses like `(3.14159 * small_radius) ** 2` would square pi as well and give a completely wrong answer.

### 1.11 Days, hours, minutes, and seconds

```python
total = 1000000

days = total // 86400
hours = (total % 86400) // 3600
minutes = (total % 3600) // 60
seconds = total % 60

print(f"{total} seconds is {days} days, {hours} hours, {minutes} minutes and {seconds} seconds")
```

Output:

```text
1000000 seconds is 11 days, 13 hours, 46 minutes and 40 seconds
```

One day is `86400` seconds (`24 * 3600`). Taking `total // 86400` gives `11` whole days with `49600` seconds left over (`total % 86400`). Dividing those leftover seconds by `3600` gives `13` whole hours, and then `(total % 3600) // 60` and `total % 60` extract the remaining `46` minutes and `40` seconds.

A quick sanity check is to make sure hours is under 24, minutes is under 60, and seconds is under 60. If any unit exceeds its cap, one of your modulo divisors is off.

### 1.12 The silent bug

Removing the braces prints the literal text:

```text
Each person pays each:.2f
```

Without `{ }`, Python treats `each:.2f` as ordinary characters inside the string rather than a variable and format specifier.

Silent bugs like this are much trickier than crashes. When a program crashes, Python immediately stops and hands you an error type and a line number. When a program runs cleanly but prints the wrong thing, it is easy to miss the mistake altogether, and you have to inspect your code line by line to see where the logic or formatting went wrong.

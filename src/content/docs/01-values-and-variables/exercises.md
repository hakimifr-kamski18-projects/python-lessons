---
title: Unit 01 exercises
sidebar:
  label: Exercises
  order: 2
---

Work through these exercises in order. Predict what each snippet will output before you run it, then check your prediction in Python.

---

## Warm-ups

### 1.1 Predict the output

Write down what each line prints before running the code:

```python
a = 5
b = 2
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
```

### 1.2 Predict the output, part two

Trace what happens to `x` on each line and predict the final output:

```python
x = 10
x = 20
x = x + 5
print(x)
```

### 1.3 What is the type?

Write down `int`, `float`, `str`, or `bool` for each value, then verify your answers by printing `type(...)` (for example, `print(type(42))`):

- `42`
- `42.0`
- `"42"`
- `"hello"`
- `True`
- `7 / 2`

---

## Core

### 1.4 Age in the year 2100

Create a variable `birth_year` set to your birth year. Calculate how old you will be in 2100 and print a sentence about it using an f-string.

Example output shape (your number will differ):

```text
In 2100 I will be 104 years old.
```

### 1.5 Temperature conversion

To convert Celsius to Fahrenheit, use this formula:

```python
fahrenheit = celsius * 9 / 5 + 32
```

Store a Celsius temperature in a variable, calculate the Fahrenheit temperature, and print both values with Fahrenheit rounded to one decimal place. Then change the `celsius` variable to a different number and run the file again without editing any other line.

### 1.6 Split a bill

Three friends share a bill of `187.50` and want to leave a 12 percent tip. Calculate the tip, the total including the tip, and what each person pays. Print the bill, the tip, the total, and each person's share, all rounded to two decimal places. Print the final line in the format `Each person pays 70.00`.

Pay attention to operator precedence in `bill * 12 / 100`. Work it out on paper first, then verify it in Python.

### 1.7 Seconds into hours and minutes

Given `total_seconds = 7385`, calculate and print how many hours, minutes, and seconds that equals using `//` and `%`.

Expected output:

```text
2 hours, 3 minutes, 5 seconds
```

### 1.8 Swap two variables

Start with these two variables:

```python
a = "first"
b = "second"
```

Write code so that `a` ends up holding `"second"` and `b` ends up holding `"first"`, then print both.

Solve this using a third temporary variable first so you can see why the order of assignments matters. Once that works, look up how Python's one-line swap `a, b = b, a` achieves the same result.

### 1.9 Broken code

This program is meant to print the total cost of 4 items at 12.50 each, but it contains three mistakes. Find all three before running the code, then fix them one at a time:

```python
Item price = 12.50
quantity = 4
total = item_price * Quantity
print(f"Total: {total)
```

---

## Stretch

### 1.10 Pizza maths

A pizza shop sells small pizzas with radius `10` and large pizzas with radius `15`. Both cost 12 dollars. Calculate the area of each pizza using `3.14159 * radius ** 2`, then print both areas and state which size gives more area per dollar.

### 1.11 Days, hours, minutes, and seconds

Take `total = 1000000` seconds and break it down into days, hours, minutes, and seconds, then print the result:

```text
1000000 seconds is 11 days, 13 hours, 46 minutes and 40 seconds
```

Write out the steps in plain English before you write any Python. It is the same `//` and `%` pattern from Exercise 1.7, applied across four units.

### 1.12 The silent bug

Take your solution to Exercise 1.6 and change this line:

```python
print(f"Each person pays {each:.2f}")
```

to this (removing the curly braces):

```python
print(f"Each person pays each:.2f")
```

Run the file. Notice that Python does not raise an error. Write one or two sentences explaining what happened and why this kind of bug is harder to catch than a crash.

---

## Check yourself

You are ready for Unit 02 when you can do these without looking at your notes:

- Create a variable, reassign it, and print its updated value.
- Use `//` and `%` to split a number into whole units and a remainder.
- Print a sentence containing both a variable and a calculation using an f-string.
- Explain what `type()` returns for `5`, `5.0`, and `"5"`, and why that distinction matters.

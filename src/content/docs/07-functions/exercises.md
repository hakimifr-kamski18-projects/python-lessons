---
title: Unit 07 exercises
sidebar:
  label: Exercises
  order: 2
---

Before writing each function below, ask yourself whether it should return a value to its caller or print output for a human. Most of these functions should return a value and leave the printing to the main program.

---

## Warm-ups

### 7.1 Predict the output

```python
def add(a, b):
    print(a + b)

result = add(2, 3)
print(result)
```

### 7.2 Predict the output

```python
def add(a, b):
    return a + b

result = add(2, 3)
print(result)
```

Compare 7.1 and 7.2, and summarize the difference in one sentence.

### 7.3 Predict the output

```python
def mystery(x):
    if x > 10:
        return "big"
    return "small"

print(mystery(20))
print(mystery(5))
print(mystery(10))
```

### 7.4 Find the bug

This function is meant to calculate the area of a rectangle, but calling it gives `None`.

```python
def area(width, height):
    result = width * height

print(area(3, 4))
```

Explain why it gives `None` and fix it.

### 7.5 Find the bug, part two

This program is meant to print the total price including tax, plus a shipping fee of 5, but it crashes.

```python
def with_tax(price):
    print(price * 1.15)

total = with_tax(20) + 5
print(total)
```

Explain what exception it raises, why it happens, and how to fix it.

### 7.6 Scope

```python
def make_name():
    name = "Ada"

make_name()
print(name)
```

What happens when you run this code, and why?

---

## Core

### 7.7 Celsius to Fahrenheit

Write a function `to_fahrenheit(celsius)` that returns the equivalent Fahrenheit temperature. Call it three times with different values and print the results from the main program.

Make sure the function itself does not call `print()`. Printing belongs to the caller.

### 7.8 Even or odd, as a function

Write `is_even(number)` so that it returns the boolean `True` or `False` (not a string). Then use it in a loop to print only the even numbers from 1 to 20.

### 7.9 Biggest of three, as a function

Write `biggest(a, b, c)` so that it returns the largest of the three values without using `max()`. Ask the user for three numbers and use your function to print the biggest one.

This wraps the logic from Exercise 3.6 into a reusable function.

### 7.10 Greeting with a default

Write `greet(name, greeting="Hello")` so that it returns a greeting string rather than printing it. Remember that parameters with default values must come after parameters without defaults.

Call it once with one argument, once with two positional arguments, and once passing `greeting` as a keyword argument.

### 7.11 BMI

Write `bmi(weight, height)` that returns the BMI value (`weight / (height ** 2)`). Then write `bmi_category(value)` that takes a BMI number and returns the matching category string from Exercise 3.11 (`"underweight"`, `"normal"`, `"overweight"`, or `"obese"`).

Finally, write a short main program that asks the user for their weight and height, calculates the BMI, and prints both the value and the category using your two functions.

### 7.12 Count vowels, as a function

Write `count_vowels(text)` so that it returns the number of vowels in `text`. Ask the user for a sentence and print the vowel count using your function.

Next, write a more general function `count_letters(text, letter)` that counts how many times any single character appears in `text`. Rewrite `count_vowels` so that it calls `count_letters` instead of looping over every character itself.

### 7.13 Statistics

Write `statistics(numbers)` that takes a list of numbers and returns three values: the smallest number, the largest number, and the average. Unpack the returned values at the call site with `low, high, avg = statistics(numbers)`.

Test your function with an empty list `[]` and see what happens. Decide what your function should do for an empty list and update it to handle that case cleanly.

### 7.14 Squares list

Write `squares_up_to(n)` so that it returns a list of the squares from `1` up to `n`. For example, `squares_up_to(4)` should return `[1, 4, 9, 16]`.

Create the accumulator list inside the function and make sure you return it.

### 7.15 Is it a prime, as a function

Write `is_prime(number)` so that it returns `True` or `False` without printing anything. Then use it in a loop to print all prime numbers below 50.

This wraps Exercise 4.15 into a function so you can call it repeatedly inside a loop.

### 7.16 Menu

Write a program with a small set of functions (one per option) and a menu inside a `while True` loop that keeps asking the user what they want to do until they choose to quit.

You can choose your own options, or reuse functions from earlier exercises:

```text
1. Celsius to Fahrenheit
2. Biggest of three
3. Count vowels
4. Quit
```

Keep the main loop short so it mostly reads input and delegates the actual work to your functions.

---

## Stretch

### 7.17 Refactor a grade calculator

First, write a small program that asks for a student's name and a score out of 100, then prints a letter grade (`A` for 90+, `B` for 80+, `C` for 70+, `D` for 60+, and `F` below 60).

Next, refactor it by pulling out a `letter_grade(score)` function and a `print_report(name, score)` function so that the main part of the program is only a few lines long and reads clearly.

Then do the same kind of refactoring on the shopping list from Exercise 6.8, splitting reading items, displaying items, and removing an item into separate functions.

### 7.18 Debugging by cutting down

The function below is supposed to return the number of words in `sentence` that are longer than three characters, but it has a bug.

```python
def count_long_words(sentence):
    words = sentence.split()
    count = 0
    for word in words:
        if len(word) > 3:
            return count
        count += 1
    return count
```

Test it on a tiny input like `"a bb ccc dddd"`. Work out what it should return, trace what it actually returns step by step, fix the bug, and explain why the misplaced `return` caused the wrong answer.

### 7.19 Recursion, a first look

A function is allowed to call itself, a technique known as **recursion**:

```python
def countdown(n):
    if n <= 0:
        print("Liftoff")
        return
    print(n)
    countdown(n - 1)

countdown(5)
```

Trace `countdown(3)` by hand line by line to see how each call finishes. Identify the condition that stops the function from calling itself forever, then rewrite `countdown` using a `while` loop instead.

### 7.20 Functions that take functions

In Python, functions are values just like numbers or strings, which means you can pass a function as an argument to another function:

```python
def apply_twice(func, value):
    return func(func(value))

def double(n):
    return n * 2

print(apply_twice(double, 5))   # 20
```

Trace `apply_twice(double, 5)` step by step, then write your own `add_one(n)` function and pass it to `apply_twice`. Notice how this connects to `sorted(words, key=len)` from Exercise 6.16, where `len` was passed without parentheses.

---

## Check yourself

Try to do these without looking at your notes:

- Define a function with parameters, call it with arguments, and explain the difference between `greet` and `greet()`.
- Explain the difference between printing a value inside a function and returning it.
- State what a function returns when there is no `return` statement.
- Explain why a local variable created inside a function cannot be accessed outside it.
- Break a multi-step program into small, focused functions called from a clean main block.

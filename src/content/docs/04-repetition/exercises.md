---
title: Unit 04 exercises
sidebar:
  label: Exercises
  order: 2
---

For every loop in this set, trace it on paper before you run it by writing down the value of each variable on each iteration. Tracing by hand is much faster than guessing and rerunning.

---

## Warm-ups

### 4.1 What does `range()` give?

Write down the exact sequence of numbers each `range()` produces, then check your answers using `list()` in Python.

```python
range(3)
range(1, 4)
range(0, 10, 3)
range(5, 0, -1)
range(2, 2)
```

Pay attention to the last one: what does a range starting at `2` and stopping before `2` produce?

### 4.2 Trace this loop

Without running it, write down the value of `total` after every iteration, then predict what the program prints.

```python
total = 0
for i in range(1, 4):
    total = total + i * 2
print(total)
```

### 4.3 Find the infinite loop

This loop is meant to print the numbers `5` down to `1`, but it never stops. Find the bug and fix it.

```python
count = 5

while count >= 1:
    print(count)
    count = count + 1
```

### 4.4 Predict `break` and `continue`

Predict the exact output of this loop before running it:

```python
for i in range(1, 8):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)
```

### 4.5 How many times?

Without running any code, determine how many times the body of each loop executes.

```python
for i in range(10):
    print(i)
```

```python
for i in range(1, 10):
    print(i)
```

```python
for i in range(0, 10, 2):
    print(i)
```

```python
for i in range(5, 0, -1):
    print(i)
```

---

## Core

### 4.6 Countdown

Ask the user for a starting number and print a countdown from that number down to `1`, followed by `"Lift off!"`.

Try writing it with `range()` using a negative step, and then try writing the same behavior with a `while` loop.

### 4.7 Times table

Ask for a number and print its multiplication table from `1` to `12`:

```text
7 x 1 = 7
7 x 2 = 14
...
7 x 12 = 84
```

### 4.8 Sum and average

Ask how many numbers the user wants to enter, then prompt for that many numbers and sum them as you go. At the end, print the total and the average, each formatted to two decimal places. If the user enters `0`, print a message instead of crashing with a division-by-zero error.

### 4.9 Count the vowels

Ask for a sentence and print how many vowels (`a`, `e`, `i`, `o`, `u`) it contains. Make sure both uppercase and lowercase vowels are counted.

### 4.10 FizzBuzz

Print the numbers from `1` to `100` using these rules:

- If the number is divisible by 3, print `Fizz` instead.
- If the number is divisible by 5, print `Buzz` instead.
- If the number is divisible by both 3 and 5, print `FizzBuzz` instead.
- Otherwise, print the number itself.

Pay close attention to the order of your `if`/`elif` checks, and inspect the first 20 outputs carefully (especially `15`).

### 4.11 Star triangle and pyramid

Ask for a number of rows and print a left-aligned triangle of stars:

```text
*
**
***
****
*****
```

Then write a second version that right-aligns the stars with leading spaces:

```text
    *
   **
  ***
 ****
*****
```

You can repeat a string with `*` (for example `" " * 4` produces four spaces). Work out how many spaces each row needs in terms of the total number of rows and the current row number.

### 4.12 Multiplication table grid

Print a 1-to-5 multiplication table grid showing every product from `1 x 1` to `5 x 5` using nested `for` loops:

```text
  1  2  3  4  5
  2  4  6  8 10
  3  6  9 12 15
  4  8 12 16 20
  5 10 15 20 25
```

Use `print(..., end="")` to keep values on the same line and a bare `print()` at the end of each row to move to the next line. If you want the columns to line up neatly, look up width formatting inside f-strings (such as `{value:3}`).

### 4.13 Guess the number

Write a number guessing game that:

- Picks a random secret integer from `1` to `100` using `import random` and `random.randint(1, 100)`.
- Repeatedly asks the user for a guess.
- Prints `"Too low"` or `"Too high"` when the guess is wrong.
- Counts valid guesses and prints the total number of attempts when the user guesses correctly.

Once that works, handle non-numeric input gracefully: if the user types something that is not a number, print a message and ask again without crashing and without counting it as a guess. For now, use the string method `.isdigit()` (which returns `True` if every character in the string is a digit) before calling `int()`. In Unit 05 you will learn the more general way to handle this with `try` and `except`.

### 4.14 Sum of digits

Ask for a positive whole number and print the sum of its digits (for example, `472` gives `13` because `4 + 7 + 2 = 13`).

Try solving this in two different ways: first by iterating over the characters of the input string and converting each digit with `int()`, and then mathematically using a `while` loop with `% 10` and `// 10`.

---

## Stretch

### 4.15 Prime check

Ask for a whole number and print whether it is prime (a number greater than 1 that is only divisible by 1 and itself).

Start by checking every potential divisor from `2` up to `number - 1`. Once that works, optimize it: if a number has no divisors up to its square root (`int(number ** 0.5)`), can it have any divisors larger than its square root?

### 4.16 Factorial

Ask for a non-negative whole number and print its factorial. For example, `5!` is `5 * 4 * 3 * 2 * 1 = 120`, and `0!` is `1`.

Try running your program with `20`, and also check `2 ** 100` in the Python console. Unlike many other programming languages, Python integers grow automatically to hold arbitrarily large numbers without overflowing.

### 4.17 Fibonacci

Print the first 20 numbers of the Fibonacci sequence, where each number is the sum of the two before it, starting with `1, 1, 2, 3, 5, 8, 13, ...`.

You will need two variables that update on every iteration. Be careful with the order of assignments so you do not overwrite a value before you still need it.

### 4.18 Collatz

Start with any positive whole number and repeat these rules until you reach `1`:

- If the number is even, divide it by 2 (`number //= 2`).
- If the number is odd, multiply it by 3 and add 1.

For example, starting at `6` produces `6, 3, 10, 5, 16, 8, 4, 2, 1`, which is `8` steps.

Ask for a starting number, print every value in the sequence, and print how many steps it took to reach `1`. Because you cannot know in advance how many steps a starting number will take, this is a natural problem for a `while number != 1:` loop.

---

## Check yourself

Try to do these without looking at your notes:

- Write a `for` loop with `range()` that prints the numbers `1` through `10`.
- Explain why `range(1, 5)` stops at `4`.
- Use an accumulator variable to sum a series of numbers inside a loop.
- Write a `while True` loop with `break` that stops when the user types `"quit"`.
- Explain the difference between `break` and `continue`.

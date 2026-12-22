---
title: Unit 04 — Repetition
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`while_loop.py`](/code/04-repetition/while_loop.py), [`for_loop.py`](/code/04-repetition/for_loop.py), [`accumulator.py`](/code/04-repetition/accumulator.py), [`break_continue.py`](/code/04-repetition/break_continue.py)

**Prerequisites:** Unit 03 (comparisons, boolean operators, and `if`/`elif`/`else` statements).

Imagine you needed to print the numbers from 1 to 100. Writing a hundred separate `print()` statements would be tedious, and if someone later asked you to print up to 10,000, you would have to rewrite the whole file. **Loops** let you tell Python to repeat a block of code automatically, either a known number of times or until some condition changes.

## 1. `while` loops

A `while` loop repeats its indented body as long as a condition remains `True`. Each pass through the loop body is called an **iteration**.

Open [`while_loop.py`](/code/04-repetition/while_loop.py) to run this example:

```python
count = 1

while count <= 5:
    print(count)
    count = count + 1

print("Done")
```

Trace the loop one iteration at a time before running it:

```text
count is 1 -> 1 <= 5 is True  -> print 1, count becomes 2
count is 2 -> 2 <= 5 is True  -> print 2, count becomes 3
count is 3 -> 3 <= 5 is True  -> print 3, count becomes 4
count is 4 -> 4 <= 5 is True  -> print 4, count becomes 5
count is 5 -> 5 <= 5 is True  -> print 5, count becomes 6
count is 6 -> 6 <= 5 is False -> loop ends, print "Done"
```

Every `while` loop has three moving parts:

1. **Initialization** before the loop (`count = 1`).
2. **A condition** checked before every iteration (`count <= 5`).
3. **An update** inside the loop that moves toward making the condition `False` (`count = count + 1`, or `count += 1`).

### Infinite loops

If you forget the update step, or if the update moves in the wrong direction, the condition stays `True` forever and the program enters an **infinite loop**.

Try temporarily deleting `count = count + 1` and running the file. Numbers will scroll continuously until you stop the program manually using your editor's Stop button or by pressing `Ctrl+C` in the terminal. Every programmer writes infinite loops by accident from time to time, so knowing how to stop a runaway program without panic is a normal part of working in Python.

### Data-driven `while` loops

A `while` loop does not have to count to a fixed number. It is especially useful when you do not know in advance how many iterations you will need, such as reading input until the user enters a sentinel value like `0`:

```python
total = 0
number = int(input("Number to add (0 to finish): "))

while number != 0:
    total = total + number
    number = int(input("Number to add (0 to finish): "))

print(f"Total: {total}")
```

Notice how the `input()` line has to appear both before the loop and again at the bottom of the loop. Later in this unit you will see how `while True` with `break` lets you write this pattern without duplicating the prompt.

## 2. `for` loops and `range()`

When you know how many times you want to repeat something, or when you want to step through a sequence of values one by one, a `for` loop is cleaner and less error-prone than a `while` loop.

Open [`for_loop.py`](/code/04-repetition/for_loop.py):

```python
for i in range(5):
    print(i)
```

This prints `0`, `1`, `2`, `3`, and `4`. Compare it side by side with the equivalent `while` loop:

```python
# while version
count = 0
while count < 5:
    print(count)
    count += 1

# for version
for i in range(5):
    print(i)
```

In the `for` version, Python handles initializing the counter, checking the end condition, and incrementing it automatically. You can give the loop variable any valid name you like. `i` is a common shorthand for a generic counter, while descriptive names make your intent clearer:

```python
for attempt in range(3):
    print(f"Attempt {attempt + 1}")
```

### How `range()` works

`range()` follows the same **start inclusive, stop exclusive** rule you saw with string slicing in Unit 02. It can take one, two, or three arguments:

```python
range(5)          # 0, 1, 2, 3, 4       (starts at 0, stops before 5)
range(1, 6)       # 1, 2, 3, 4, 5       (starts at 1, stops before 6)
range(2, 11, 2)   # 2, 4, 6, 8, 10      (starts at 2, stops before 11, step of 2)
range(10, 0, -1)  # 10, 9, 8, ..., 1    (counts down with step of -1)
```

To inspect the exact numbers a `range()` produces without writing a loop, wrap it in `list()` and print it:

```python
print(list(range(2, 11, 2)))   # [2, 4, 6, 8, 10]
```

Two details trip people up frequently:

- **Off-by-one at the end:** Because `stop` is excluded, printing the numbers `1` through `5` requires `range(1, 6)`, not `range(1, 5)`. Your `stop` value needs to be one past the last number you want.
- **Counting backwards requires a negative step:** `range(10, 0)` uses the default step of `+1`, so starting at `10` and trying to step upward toward `0` immediately produces an empty range (`[]`). To count down, you must pass `-1` as the third argument: `range(10, 0, -1)`.

### Iterating over strings

A `for` loop can **iterate** directly over the characters of a string without using `range()`:

```python
for letter in "Python":
    print(letter)
```

It can also iterate over the words returned by `.split()`:

```python
sentence = "the quick brown fox"

for word in sentence.split():
    print(word.upper())
```

`split()` returns a list of strings (which you will explore in depth in Unit 06), and the `for` loop visits one word per iteration.

## 3. The accumulator pattern

One of the most useful patterns in programming is the **accumulator** pattern: you initialize a variable before a loop, update it on each iteration, and use the final result after the loop finishes.

Open [`accumulator.py`](/code/04-repetition/accumulator.py) to explore the main variations.

### Summing numbers

```python
total = 0

for number in range(1, 6):
    total = total + number

print(total)   # 15
```

Tracing `total` across each iteration makes the pattern crystal clear:

```text
Start:  total = 0
Pass 1: number = 1 -> total = 0 + 1 = 1
Pass 2: number = 2 -> total = 1 + 2 = 3
Pass 3: number = 3 -> total = 3 + 3 = 6
Pass 4: number = 4 -> total = 6 + 4 = 10
Pass 5: number = 5 -> total = 10 + 5 = 15
```

### Counting matches

Combine an accumulator with an `if` statement to count how many items satisfy a condition:

```python
count = 0

for number in range(1, 101):
    if number % 2 == 0:
        count += 1

print(count)   # 50
```

### Building a string

Start with an empty string `""` and concatenate pieces onto it during each iteration:

```python
result = ""

for word in ["python", "is", "fun"]:
    result = result + word + " "

print(result.strip())   # "python is fun"
```

Notice that adding `" "` after every word leaves an extra space at the end, which `.strip()` removes cleanly afterward.

### Tracking the maximum so far

```python
biggest = 0

for number in [3, 7, 2, 9, 4]:
    if number > biggest:
        biggest = number

print(biggest)   # 9
```

Think carefully about the starting value here. Starting `biggest` at `0` works for positive numbers, but what if every number in the sequence were negative, like `[-5, -2, -9]`? None of them would be greater than `0`, so `biggest` would wrongly stay `0`. In Unit 06 you will see how initializing `biggest` to the first element of a list solves this cleanly.

### Repeating a user-chosen number of times

Combining `input()`, `int()`, and `range()` lets the user decide how many iterations to run:

```python
count = int(input("How many numbers? "))
total = 0

for i in range(count):
    number = float(input(f"Number {i + 1}: "))
    total += number

print(f"Total: {total}")
```

Because `range(count)` starts at `0`, displaying `i + 1` in the prompt shows human-friendly numbering (`Number 1:`, `Number 2:`, and so on).

## 4. `break` and `continue`

Python gives you two keywords to alter the flow inside a loop. Open [`break_continue.py`](/code/04-repetition/break_continue.py) to run both examples:

- `break` exits the loop immediately, skipping all remaining iterations.
- `continue` skips the rest of the **current** iteration and jumps straight to the next one.

```python
for number in range(1, 11):
    if number == 5:
        break
    print(number)
# Prints: 1, 2, 3, 4
```

```python
for number in range(1, 11):
    if number == 5:
        continue
    print(number)
# Prints: 1, 2, 3, 4, 6, 7, 8, 9, 10
```

### `while True` with `break`

The most common and readable use of `break` is pairing it with `while True` for loops whose exit condition naturally happens in the middle of the loop body:

```python
total = 0

while True:
    text = input("Number to add, or q to finish: ").strip()

    if text.lower() == "q":
        break

    total += int(text)

print(f"Total: {total}")
```

`while True` runs indefinitely until the `break` statement is reached. Unlike the earlier `while number != 0:` example, you only have to write the `input()` prompt once, and the stopping condition sits right where a reader expects to see it.

## 5. Nested loops

Just as you can put an `if` inside an `if`, you can put a loop inside another loop. For every single iteration of the outer loop, the inner loop runs completely from start to finish:

```python
for row in range(1, 6):
    for star in range(row):
        print("*", end="")
    print()
```

This prints a five-row triangle of stars:

```text
*
**
***
****
*****
```

By default, `print()` adds a newline character at the end of its output. Passing `end=""` tells `print()` not to start a new line, so all the stars in a row stay together. Once the inner loop finishes a row, the bare `print()` at the end of the outer loop moves to the next line.

Tracing the first three outer iterations makes the nesting concrete:

```text
row = 1 -> inner loop runs for star = 0       -> prints "*"   then newline
row = 2 -> inner loop runs for star = 0, 1    -> prints "**"  then newline
row = 3 -> inner loop runs for star = 0, 1, 2 -> prints "***" then newline
```

## 6. Putting it together

Here is a number guessing game that combines `while True`, `break`, an accumulator (`attempts`), and branching:

```python
import random

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You took {attempts} attempts")
        break
```

`import random` loads Python's built-in `random` module (you will learn more about modules in Unit 10), and `random.randint(1, 100)` returns a random integer between `1` and `100`, inclusive of both endpoints.

Try extending this game on your own before starting the exercises:

- Limit the player to 7 guesses, printing the secret number if they run out.
- Change the range to `1` to `1000` and notice how few extra guesses you need if you always guess the midpoint.
- Wrap the game in an outer `while True` loop that asks whether the player wants to play again when a round ends.

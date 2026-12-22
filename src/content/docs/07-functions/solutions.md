---
title: Unit 07 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 7.1 and 7.2

Exercise 7.1 prints `5` and then `None`. Inside `add`, `print(a + b)` displays `5`, and because there is no `return` statement, the function returns `None`. That `None` gets stored in `result` and printed on the next line.

Exercise 7.2 prints `5` once. Nothing is printed inside `add`, and `return a + b` hands `5` back to `result`, which is then printed.

In one sentence: `print()` displays a value on the screen for a human, whereas `return` hands a value back to the code that called the function.

### 7.3 Predict the output

```text
big
small
small
```

In `mystery(10)`, the condition `10 > 10` is `False`, so execution skips the first `return` and reaches `return "small"`. This is also a neat example of the early return pattern: the first `return` exits the function when the special case matches, and the final line handles everything else.

### 7.4 Find the bug

The original function calculates `width * height` into a local variable `result` and then finishes without returning it, so the caller receives `None`.

```python
def area(width, height):
    return width * height

print(area(3, 4))   # 12
```

Because `return` can evaluate an expression directly, you do not need the temporary `result` variable.

### 7.5 Find the bug, part two

`with_tax(20)` prints `23.0` and returns `None`, so `with_tax(20) + 5` attempts to evaluate `None + 5` and raises a `TypeError` mentioning `NoneType`.

```python
def with_tax(price):
    return price * 1.15

total = with_tax(20) + 5
print(total)   # 28.0
```

Whenever you see `NoneType` in an arithmetic `TypeError`, check whether a function you called forgot to return a value.

### 7.6 Scope

Running the code raises `NameError: name 'name' is not defined`. The variable `name` is local to `make_name()` and ceases to exist once the function finishes.

To get a value out of a function, return it and assign the result in the caller:

```python
def make_name():
    return "Ada"

name = make_name()
print(name)
```

---

## Core

### 7.7 Celsius to Fahrenheit

```python
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

print(to_fahrenheit(0))     # 32.0
print(to_fahrenheit(100))   # 212.0
print(to_fahrenheit(37))    # 98.6
```

Keeping `print()` outside `to_fahrenheit` means the function can be reused in calculations, lists, or comparisons without forcing screen output. Testing with known benchmarks like `0` (`32.0`) and `100` (`212.0`) is a quick way to verify your formula.

### 7.8 Even or odd, as a function

```python
def is_even(number):
    return number % 2 == 0

for i in range(1, 21):
    if is_even(i):
        print(i)

# Or collect them in a list:
evens = []
for i in range(1, 21):
    if is_even(i):
        evens.append(i)
print(evens)
```

Because `number % 2 == 0` already evaluates to `True` or `False`, you can return it directly instead of writing an `if`/`else` block that returns `True` in one branch and `False` in the other.

### 7.9 Biggest of three, as a function

```python
def biggest(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c

x = int(input("First: "))
y = int(input("Second: "))
z = int(input("Third: "))

print(f"The biggest is {biggest(x, y, z)}")
```

If neither `a` nor `b` is the largest, `c` must be, so the final `return c` needs no `if` condition.

### 7.10 Greeting with a default

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ada"))                        # Hello, Ada!
print(greet("Ada", "Good morning"))        # Good morning, Ada!
print(greet("Ada", greeting="Hi"))         # Hi, Ada!
print(greet(greeting="Hi", name="Ada"))    # Hi, Ada!
```

When you pass arguments by keyword, as in the last line, you can list them in any order because Python matches them by parameter name rather than position.

### 7.11 BMI

```python
def bmi(weight, height):
    return weight / (height ** 2)

def bmi_category(value):
    if value < 18.5:
        return "underweight"
    if value < 25:
        return "normal"
    if value < 30:
        return "overweight"
    return "obese"

weight = float(input("Weight in kg: "))
height = float(input("Height in metres: "))

value = bmi(weight, height)
print(f"BMI: {value:.1f}, which is {bmi_category(value)}")
```

Compared with the single-block version in Exercise 3.11, the main program is now just four lines, and each function has one clear job.

### 7.12 Count vowels, as a function

```python
def count_letters(text, letter):
    count = 0
    for character in text:
        if character == letter:
            count += 1
    return count

def count_vowels(text):
    text = text.lower()
    total = 0
    for vowel in "aeiou":
        total += count_letters(text, vowel)
    return total

sentence = input("Sentence: ")
print(f"Vowels: {count_vowels(sentence)}")
```

Calling `.lower()` inside `count_vowels` means the caller does not have to remember to normalize the case before calling the function. `count_vowels` loops through the five vowels and delegates the character-counting loop to `count_letters`.

### 7.13 Statistics

```python
def statistics(numbers):
    if not numbers:
        return None, None, None

    smallest = numbers[0]
    largest = numbers[0]
    total = 0

    for number in numbers:
        if number < smallest:
            smallest = number
        if number > largest:
            largest = number
        total += number

    average = total / len(numbers)
    return smallest, largest, average

low, high, avg = statistics([4, 7, 2, 9, 4])
print(f"low {low}, high {high}, average {avg:.2f}")
```

Without the `if not numbers:` guard, an empty list raises an `IndexError` on `numbers[0]` (or a `ZeroDivisionError` when dividing by `len(numbers)`). Returning `None, None, None` lets the caller still unpack three values safely, though raising a `ValueError` or returning `0` for the average are also reasonable design choices as long as you choose intentionally.

### 7.14 Squares list

```python
def squares_up_to(n):
    result = []
    for number in range(1, n + 1):
        result.append(number ** 2)
    return result

print(squares_up_to(4))   # [1, 4, 9, 16]
```

Remember that `range(1, n + 1)` is needed so `n` itself is included, and returning `result` hands the newly built list back before the local variable disappears.

### 7.15 Is it a prime, as a function

```python
def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True

for number in range(2, 50):
    if is_prime(number):
        print(number, end=" ")
print()
```

Returning `False` as soon as a divisor is found replaces the boolean flag variable you needed in Exercise 4.15. If the loop finishes without finding any divisor, the function reaches `return True`.

### 7.16 Menu

```python
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def biggest(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= c:
        return b
    return c

def count_vowels(text):
    count = 0
    for character in text.lower():
        if character in "aeiou":
            count += 1
    return count

def show_menu():
    print()
    print("1. Celsius to Fahrenheit")
    print("2. Biggest of three")
    print("3. Count vowels")
    print("4. Quit")

while True:
    show_menu()
    choice = input("Choose: ").strip()

    if choice == "1":
        celsius = float(input("Celsius: "))
        print(f"{to_fahrenheit(celsius):.1f} F")
    elif choice == "2":
        a = float(input("First: "))
        b = float(input("Second: "))
        c = float(input("Third: "))
        print(f"Biggest: {biggest(a, b, c)}")
    elif choice == "3":
        text = input("Text: ")
        print(f"Vowels: {count_vowels(text)}")
    elif choice == "4":
        print("Bye")
        break
    else:
        print("I did not understand that choice")
```

Notice how the main `while True` loop stays easy to scan because all the real logic lives in small, named functions above it.

---

## Stretch

### 7.17 Refactor a grade calculator

```python
def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

def print_report(name, score):
    grade = letter_grade(score)
    print(f"{name} scored {score}, which is a {grade}")

name = input("Name: ").strip().title()
score = int(input("Score out of 100: "))
print_report(name, score)
```

Printing inside `print_report` makes sense because displaying output is that function's entire purpose, while `letter_grade` stays pure and returns a string.

Here is one way to refactor the shopping list from Exercise 6.8:

```python
def read_items():
    items = []
    while True:
        item = input("Item (or 'done' to finish): ").strip()
        if item.lower() == "done":
            break
        if item:
            items.append(item)
    return items

def show_items(items):
    for item in items:
        print(f"  - {item}")

def remove_item(items, item):
    if item in items:
        items.remove(item)
        return True
    return False

items = read_items()
print(f"{len(items)} items:")
show_items(items)
```

Notice that `remove_item` mutates the list in place and returns `True` or `False` so the caller can decide what message to show. Alternatively, you could build and return a new list without mutating the original.

### 7.18 Debugging by cutting down

For `"a bb ccc dddd"`, only `"dddd"` is longer than three characters, so the expected answer is `1`. Here is what the buggy version actually does:

```text
word = "a"    (len 1, not > 3) -> count becomes 1
word = "bb"   (len 2, not > 3) -> count becomes 2
word = "ccc"  (len 3, not > 3) -> count becomes 3
word = "dddd" (len 4, > 3)     -> returns 3 immediately
```

It counts the short words instead and exits the function as soon as it sees the first long word. Unlike `continue` (which skips one iteration) or `break` (which exits only the loop), `return` exits the entire function immediately.

The fixed version increments `count` inside the `if` and returns after the loop finishes:

```python
def count_long_words(sentence):
    count = 0
    for word in sentence.split():
        if len(word) > 3:
            count += 1
    return count
```

### 7.19 Recursion, a first look

Tracing `countdown(3)`:

```text
countdown(3): 3 <= 0 is False -> prints 3 -> calls countdown(2)
  countdown(2): 2 <= 0 is False -> prints 2 -> calls countdown(1)
    countdown(1): 1 <= 0 is False -> prints 1 -> calls countdown(0)
      countdown(0): 0 <= 0 is True -> prints Liftoff -> returns
    countdown(1) finishes
  countdown(2) finishes
countdown(3) finishes
```

What stops the recursion is the **base case**, `if n <= 0:`. Because every recursive call reduces `n` by 1, it is guaranteed to reach `0` eventually. Without a base case (or if `n` never moved toward it), Python would eventually stop the infinite chain with a `RecursionError`.

The equivalent `while` loop is simpler to read for a straightforward countdown:

```python
def countdown(n):
    while n > 0:
        print(n)
        n -= 1
    print("Liftoff")
```

### 7.20 Functions that take functions

Tracing `apply_twice(double, 5)`:

```text
func = double, value = 5
inner call: func(value) = double(5) = 10
outer call: func(10)    = double(10) = 20
```

Passing your own `add_one` function works the same way:

```python
def add_one(n):
    return n + 1

print(apply_twice(add_one, 5))   # 7 (5 -> 6 -> 7)
```

This is the same mechanism behind `sorted(words, key=len)` in Exercise 6.16. Writing `len` without parentheses passes the function itself as a value so `sorted()` can call it on each element when comparing them.

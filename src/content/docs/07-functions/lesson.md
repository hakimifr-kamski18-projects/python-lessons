---
title: Unit 07 — Functions
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`first_function.py`](/code/07-functions/first_function.py), [`return_values.py`](/code/07-functions/return_values.py), [`scope.py`](/code/07-functions/scope.py), [`broken_functions.py`](/code/07-functions/broken_functions.py)

**Prerequisites:** Unit 06 (lists, iterating with loops, and building results with the accumulator pattern).

Suppose you write a loop that asks for five numbers and calculates their average, highest value, and lowest value. Later in the same program, you need to do the exact same calculation for ten different numbers, and then again for another group. Copying and pasting the same block of code over and over works at first, until you spot a bug and have to track down every single copy to fix it.

A **function** solves this by letting you bundle a piece of work under a name and reuse it whenever you need it. You have already been calling built-in functions like `print()`, `len()`, and `input()` since the beginning of the course. In this unit, you will write your own.

## 1. Defining and calling a function

Open [`first_function.py`](/code/07-functions/first_function.py) to run these examples as you read.

```python
def greet():
    print("Hello!")
    print("Welcome to Python.")

greet()
greet()
greet()
```

A function definition starts with the `def` keyword, followed by the function name, parentheses `()`, and a colon. Everything indented underneath forms the function body, following the same indentation rules as `if` statements and loops. Good function names usually act as verbs or describe what they give back, such as `calculate_tax` or `is_prime`.

There are three details to keep in mind when you start writing functions.

First, **defining a function does not run it**. When Python reads a `def` block, it stores the recipe under that name and moves on without executing the body. If you delete the three `greet()` calls above and run the file, nothing happens. The body only runs when you call the function.

Second, **the parentheses are required even when there is nothing inside them**. Writing `greet()` calls the function, while writing `greet` without parentheses simply refers to the function object itself and produces neither output nor an error. Forgetting the parentheses is a sneaky bug because Python stays completely silent about it.

Third, functions do more than save typing. They let you fix a bug in one place instead of ten, and more importantly, they let you hide complexity behind a clear name. Once a function works, you can call it without holding all of its internal steps in your head.

## 2. Parameters and arguments

A function that does the exact same thing on every call has limited use. To make a function flexible, you can give it **parameters**, which are variable names listed inside the parentheses of the `def` line that receive values when the function is called. The actual values you pass in at the call site are called **arguments**.

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Ada")
greet("Grace")
```

When `greet("Ada")` runs, Python creates a variable called `name` inside the function and assigns `"Ada"` to it. When `greet("Grace")` runs next, `name` starts out as `"Grace"`.

Python does not restrict what type of value you pass into a parameter. Calling `greet(42)` works fine because an f-string converts numbers to text automatically. However, if a function performs arithmetic on a parameter, passing the wrong type can produce surprising results or a `TypeError`:

```python
def double(number):
    print(number * 2)

double(5)       # 10
double("ab")    # abab
double("5")     # 55
```

Notice `double("5")` giving `"55"`. The function did exactly what `* 2` means for a string, which is why converting user input from `input()` to `int` or `float` before passing it to a numeric function still matters.

### Multiple parameters

You can accept more than one parameter by separating them with commas. Arguments are matched to parameters by position, so order matters.

```python
def describe(name, age):
    print(f"{name} is {age} years old")

describe("Ada", 36)
```

Calling `describe(36, "Ada")` will not raise an error, because Python has no way of knowing that `36` is not a name. It will simply print `36 is Ada years old`.

### Default parameter values and keyword arguments

You can give a parameter a **default value** in the `def` line. If the caller omits that argument, Python uses the default instead.

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Ada")                  # Hello, Ada!
greet("Ada", "Good morning")  # Good morning, Ada!
greet("Ada", greeting="Hi")   # Hi, Ada!
```

Any parameter with a default value must come after all parameters without defaults. Putting a default parameter first causes a `SyntaxError`, because Python would not know which parameter a single positional argument belongs to.

In the third call above, `greeting="Hi"` is a **keyword argument**, where you pass a value by explicitly naming the parameter. Keyword arguments are especially handy when a function has several optional parameters and you only want to override one of them.

## 3. Returning values

Open [`return_values.py`](/code/07-functions/return_values.py). Understanding the difference between `print()` and `return` is the most important concept in this unit.

```python
def double(number):
    return number * 2

result = double(5)
print(result)          # 10
print(double(5) + 1)   # 11
```

The `return` statement hands a value back to the code that called the function, allowing the caller to store it in a variable, use it in arithmetic, pass it to another function, or compare it in an `if` statement.

### `print()` shows a human, `return` gives a value to your program

Compare these two functions side by side:

```python
def double_print(number):
    print(number * 2)

def double_return(number):
    return number * 2

x = double_print(5)     # prints 10, and x is None
y = double_return(5)    # prints nothing, and y is 10
```

Calling `double_print(5)` displays `10` on the screen, but it hands nothing back to the caller, so `x` ends up holding `None`. Calling `double_return(5)` displays nothing on its own, yet `y` receives the actual number `10`.

Think of `print()` as shouting an answer across the room where a person can hear it, while `return` is handing the answer directly to the code that asked for it. Look at what happens when you try to do math with the result of each one:

```python
print(double_print(5) + 1)     # TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
print(double_return(5) + 1)    # 11
```

Whenever you see an error mentioning `NoneType` in a calculation, check whether a function earlier in the expression forgot to `return` its result.

### Missing `return` statements

If a function reaches the end of its body without hitting a `return` statement, Python automatically returns `None`.

```python
def add(a, b):
    total = a + b

print(add(2, 3))     # None
```

Here, `add` computes `5`, stores it in `total`, and then throws it away the moment the function finishes.

### Early returns

As soon as Python executes a `return` statement, the function ends immediately and hands back that value. Any lines after it in the function are skipped, even if the `return` happens inside a loop.

This makes the **early return** pattern very clean for handling special cases first:

```python
def check(number):
    if number < 0:
        return "negative"
    if number == 0:
        return "zero"
    return "positive"
```

Because a negative number exits the function on the first `return`, you do not need nested `elif` and `else` blocks for the remaining cases. Both styles work, so use whichever reads more clearly to you.

### Returning multiple values

A function can return more than one value at once by separating them with commas. The caller can receive all of them by placing the same number of variable names on the left side of the assignment:

```python
def min_and_max(numbers):
    return min(numbers), max(numbers)

low, high = min_and_max([3, 1, 4, 1, 5])
print(low, high)     # 1 5
```

Behind the scenes, the comma packages those values into a **tuple** (an immutable sequence that you will explore in Unit 08), and `low, high = ...` unpacks them into separate variables.

## 4. Scope

Open [`scope.py`](/code/07-functions/scope.py). **Scope** determines which parts of a program can see and use a given variable.

```python
def double(number):
    result = number * 2
    return result

double(5)
print(result)      # NameError: name 'result' is not defined
```

A variable created inside a function (including its parameters) is a **local variable**. It only exists while that function is running, and it disappears as soon as the function finishes. Outside the function, `result` does not exist at all.

Variables defined at the top level of a file are **global variables**, and functions can read them if needed:

```python
message = "hello"

def show():
    print(message)      # works, reads the global variable

show()                  # hello
```

However, assigning to that same name inside a function does not change the global variable. Instead, it creates a brand-new local variable that **shadows** (hides) the global one for the duration of the function call:

```python
message = "hello"

def change():
    message = "goodbye"     # creates a new local variable
    print(message)

change()                # goodbye
print(message)          # hello (unchanged)
```

A good rule of thumb is to treat every function as self-contained. Pass in everything it needs through parameters, and send out everything it produces with `return`. Relying on or modifying variables outside a function makes programs much harder to follow and debug.

## 5. Functions calling functions

Functions become far more powerful when you compose them, using smaller functions as building blocks inside larger ones.

```python
def area_of_rectangle(width, height):
    return width * height

def cost_of_floor(width, height, price_per_square_metre):
    return area_of_rectangle(width, height) * price_per_square_metre

print(cost_of_floor(3, 4, 25))   # 300
```

`cost_of_floor` calls `area_of_rectangle` without needing to repeat its formula. Every function must be defined before it is actually called, though the order in which two functions are defined relative to each other does not matter as long as both definitions have run before the first call happens.

If you want to practice spotting common function mistakes, open [`broken_functions.py`](/code/07-functions/broken_functions.py) and try fixing each broken snippet before checking the comments.

## 6. Putting it together: refactoring

To **refactor** code means to reorganize it for clarity or reuse without changing what it does. Take the number guessing game from Unit 04 and split the input validation into its own function:

```python
import random

def get_guess():
    while True:
        text = input("Guess a number between 1 and 100: ").strip()
        if text.isdigit():
            return int(text)
        print("That is not a number, try again")

def play():
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        guess = get_guess()
        attempts += 1

        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print(f"Correct! You took {attempts} attempts")
            return attempts

play()
```

Read through `play()` now. Because the messy details of validating user input live inside `get_guess()`, `play()` reads almost like a plain-English description of the game. That clarity is the real payoff of organizing your programs with functions.

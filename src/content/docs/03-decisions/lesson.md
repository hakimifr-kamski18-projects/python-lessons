---
title: Unit 03 — Making decisions
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`comparisons.py`](/code/03-decisions/comparisons.py), [`if_demo.py`](/code/03-decisions/if_demo.py), [`logic.py`](/code/03-decisions/logic.py), [`grade.py`](/code/03-decisions/grade.py)

**Prerequisites:** Unit 02 (`input()`, type conversions like `int()` and `float()`, and string methods).

So far, every program you have written runs from top to bottom in a straight line, executing the exact same lines every time. Real programs need to react to the data they receive and take different paths depending on the situation. In Python, you do that with comparisons, boolean logic, and `if` statements.

## 1. Comparisons and booleans

Every decision in a program comes down to a question whose answer is either `True` or `False` (a **boolean** value). Comparison operators compare two values and produce one of those two booleans.

Open [`comparisons.py`](/code/03-decisions/comparisons.py) to run these yourself:

```python
print(5 > 3)      # True
print(5 < 3)      # False
print(5 == 5)     # True
print(5 != 3)     # True
print(5 >= 5)     # True
print(5 <= 4)     # False
```

Python has six comparison operators: `>` (greater than), `<` (less than), `==` (equal to), `!=` (not equal to), `>=` (greater than or equal to), and `<=` (less than or equal to).

### Assignment (`=`) versus equality (`==`)

The single most common syntax mistake in this unit is mixing up `=` and `==`. They look similar, but they do completely different jobs:

- `=` is **assignment**. It stores a value in a variable.
- `==` is **equality comparison**. It asks whether two values are equal and evaluates to `True` or `False`.

Reading each one out loud as a sentence helps keep them separate. Read `age = 25` as "age gets 25", and read `age == 25` as "is age equal to 25?".

```python
age = 25
print(age == 25)   # True
print(age == 26)   # False
```

If you accidentally write a single `=` inside an `if` condition, such as `if age = 25:`, Python stops immediately with a `SyntaxError` because an `if` statement expects a condition to test, not an assignment.

### Comparing strings

The same six comparison operators work on strings as well as numbers:

```python
print("apple" == "apple")     # True
print("apple" == "Apple")     # False (case matters)
print("apple" < "banana")     # True (alphabetical order)
print("Zebra" < "apple")      # True (uppercase letters sort before lowercase)
```

Notice the last example. Python compares strings character by character using their underlying character codes, and all uppercase letters (`A`–`Z`) have lower codes than lowercase letters (`a`–`z`). Because of that, `"Zebra"` comes before `"apple"`.

In practice, when you compare text typed by a user, normalize it first with `.strip().lower()` so extra spaces or capitalization do not cause surprises:

```python
answer = input("Continue? ").strip().lower()
print(answer == "yes")   # True for "yes", "Yes", "YES", or " yes "
```

## 2. The `if` statement

An `if` statement lets you run a block of code only when a condition evaluates to `True`. Open [`if_demo.py`](/code/03-decisions/if_demo.py) to experiment with these examples.

```python
age = 20

if age >= 18:
    print("You can vote")
```

Notice three details about the syntax:

1. The condition line ends with a colon (`:`).
2. The body of the `if` statement is indented underneath it.
3. The indented lines run only if the condition is `True`. If you change `age` to `15`, nothing is printed.

Try breaking the example on purpose once or twice to see what Python tells you. Removing the colon raises a `SyntaxError`, and removing the indentation raises an `IndentationError`. Seeing those errors on a tiny three-line program makes them much easier to recognize later.

### Indentation is part of the syntax

Many languages use curly braces `{}` to group lines of code together. Python uses **indentation** (leading whitespace) instead. Everything indented at the same level under an `if` belongs to that block, and the block ends as soon as the indentation returns to the previous level.

The standard convention in Python is four spaces per indentation level. Configure your editor so the Tab key inserts four spaces, and never mix tabs and spaces in the same file. If Python reports an `IndentationError` on a line that looks visually aligned, hidden tabs mixed with spaces are usually the culprit.

### `else`

When you want one block to run if the condition is `True` and an alternative block to run if it is `False`, add an `else` branch:

```python
age = 15

if age >= 18:
    print("You can vote")
else:
    print("Too young to vote")
```

With an `if`/`else` pair, exactly one of the two branches always runs, never both and never neither.

### `elif` and branch order

When you have more than two possible outcomes, chain them with `elif` (short for "else if"):

```python
score = 75

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("Needs work")
```

Python evaluates an `if`/`elif`/`else` chain **from top to bottom** and executes **only the first branch whose condition is `True`**. Even if a later condition would also be `True`, Python skips the rest of the chain once it finds a match.

Because of this, the order of your conditions matters. Look at this broken version:

```python
score = 95

if score >= 70:
    print("C or better")
elif score >= 90:
    print("A")
```

For `score = 95`, the first condition `score >= 70` is already `True`, so this prints `C or better` and never reaches `elif score >= 90:`. That second branch is completely unreachable for any score. Whenever your conditions overlap like this, put the strictest or most specific condition first.

### Using `pass` as a placeholder

Occasionally you will see `pass` inside an `if` block:

```python
if x > 5:
    pass
```

Because Python requires at least one indented statement inside a block, `pass` acts as an explicit "do nothing" placeholder. It is useful to recognize when reading other people's code, though you should avoid leaving unfinished `pass` blocks sitting around in finished programs.

## 3. Combining conditions

Real decisions often depend on more than one condition at once. Python provides three **logical operators** (`and`, `or`, and `not`) to combine boolean expressions. Open [`logic.py`](/code/03-decisions/logic.py) to try them out.

```python
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("You can enter")
```

Here is how each logical operator behaves:

- `and` evaluates to `True` only when **both** sides are `True`.
- `or` evaluates to `True` when **at least one** side is `True`.
- `not` flips `True` to `False` and `False` to `True`.

```python
print(True and True)      # True
print(True and False)     # False
print(True or False)      # True
print(False or False)     # False
print(not True)           # False
```

### The `or` trap

A classic beginner mistake is writing an `or` condition the way you would say it in English:

```python
answer = input("Continue? ")

if answer == "yes" or "y":
    print("Continuing")
```

If you run this and type `no`, it still prints `Continuing`. Why? Because `or` joins two complete expressions, so Python reads that line as `(answer == "yes") or ("y")`. The left side `answer == "yes"` is `False`, but the right side is just the string `"y"`, not a comparison. As you will see in the next section, any non-empty string counts as true in Python, so the whole condition is always true no matter what the user typed.

To fix it, write out both comparisons explicitly:

```python
if answer == "yes" or answer == "y":
    print("Continuing")
```

Even cleaner, you can check whether `answer` is one of several values using `in` with a list (square brackets, which you will study in full in Unit 06):

```python
if answer in ["yes", "y"]:
    print("Continuing")
```

This reads naturally ("is `answer` in this group of choices?") and avoids repeating the variable name.

### Chained comparisons

Python lets you chain comparisons together the way you would in mathematics:

```python
age = 25

if 18 <= age < 65:
    print("Working age")
```

This does the exact same thing as `if age >= 18 and age < 65:`, and is often much easier to read when checking whether a value falls within a range.

### Membership checks with `in` and `not in`

You can also use `in` and `not in` to check whether a substring appears inside a string:

```python
name = "Ada Lovelace"

if "Ada" in name:
    print("Found it")

if "xyz" not in name:
    print("Not there")
```

Like `==`, substring checks are case-sensitive, so convert both sides with `.lower()` if case should not matter.

## 4. Truthiness

In Python, every value can be treated as either true (**truthy**) or false (**falsy**) when used in a condition, even if it is not literally `True` or `False`.

The rule is simple: **zero and empty things are falsy, and almost everything else is truthy**. Specifically, `0`, `0.0`, `""` (empty string), `[]` (empty list), and `None` are all falsy. You can check how Python evaluates any value by passing it to `bool()`:

```python
print(bool("hello"))   # True
print(bool("False"))   # True (it is a non-empty string!)
print(bool(""))        # False
print(bool(5))         # True
print(bool(0))         # False
print(bool([]))        # False
```

Watch out for `"False"`. Because it is a string with five characters in it, it is non-empty and therefore truthy.

Truthiness is what makes this common pattern work cleanly:

```python
name = input("Name: ").strip()

if name:
    print(f"Hello, {name}")
else:
    print("You did not enter a name")
```

If the user types nothing (or only spaces, which `.strip()` removes), `name` becomes `""`, which is falsy, so the `else` branch runs. If they type any non-empty name, `name` is truthy and the `if` branch runs. Writing `if name:` is shorter and more idiomatic than `if name != "":`, and you will see it throughout Python code.

## 5. Nested `if` statements

You can place an `if` statement inside another `if` statement, which is called **nesting**:

```python
age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("Welcome")
    else:
        print("Go buy a ticket")
else:
    print("Too young")
```

You can also write the exact same logic in a flatter `if`/`elif`/`else` chain using `and`:

```python
if age >= 18 and has_ticket:
    print("Welcome")
elif age >= 18:
    print("Go buy a ticket")
else:
    print("Too young")
```

Neither version is universally better, and both are valid. As a rule of thumb, deep nesting quickly becomes hard to follow, so prefer a flat `elif` chain with `and` when the conditions are part of the same decision, and nest when one decision genuinely depends on the outcome of another.

## 6. Putting it together

Open [`grade.py`](/code/03-decisions/grade.py) to see a complete program that puts input normalization, type conversion, and an `if`/`elif`/`else` chain together:

```python
name = input("Name: ").strip().title()
score = int(input("Score out of 100: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"{name} scored {score}, which is a {grade}")
```

Before moving on to the exercises, try modifying `grade.py` on your own with a few extensions:

- Print `"Passed"` if the grade is not `"F"` (using `!=` or `in`).
- Add a `"Merit"` message when the grade is `"A"`.
- Ask whether the student attended every class, and only award `"Merit"` if they got an `"A"` **and** attended every class.
- Print a warning if someone enters a score above `100` or below `0`, paying close attention to where in the `if`/`elif` chain that check needs to go so it is not shadowed by `score >= 90`.

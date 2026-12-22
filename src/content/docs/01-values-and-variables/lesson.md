---
title: Unit 01 — Values and variables
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`variables.py`](/code/01-values-and-variables/variables.py), [`types.py`](/code/01-values-and-variables/types.py), [`arithmetic.py`](/code/01-values-and-variables/arithmetic.py), [`fstrings.py`](/code/01-values-and-variables/fstrings.py)

**Prerequisites:** Unit 00 (running a `.py` file and reading basic error messages).

In Unit 00, you printed fixed lines of text. That works when the output never changes, but look at what happens as soon as numbers are involved:

```python
print("The price is 20 dollars")
print("The tax is 3 dollars")
print("The total is 23 dollars")
```

Here, every number is baked directly into the text. If the price changes to 50, you have to edit multiple lines and redo the arithmetic in your head.

**Variables** let you store values under a name and compute new values from them:

```python
price = 20
tax = 3
total = price + tax
print(f"The total is {total} dollars")
```

Now if you change `price` to `50` and run the file again, `total` updates automatically.

## 1. Variables and assignment

Open [`variables.py`](/code/01-values-and-variables/variables.py) to follow along with these examples.

A **variable** is a name that refers to a value. You create one using the assignment operator `=`:

```python
age = 25
name = "Ada"
```

In Python, `=` does not mean "is equal to" the way it does in maths. It means "evaluate the expression on the right, and bind the name on the left to that value". Read `age = 25` as "`age` gets `25`".

Because of that direction, the variable name always goes on the left and the value always goes on the right. Writing `25 = age` is a `SyntaxError` because you cannot assign a value to a literal number.

### Naming rules and conventions

Python enforces four strict rules for variable names:

- Names can contain only letters, digits, and underscores (`_`). Spaces are not allowed.
- A name cannot start with a digit (`first_place` is valid, while `1st_place` is a `SyntaxError`).
- Names are case-sensitive, so `age` and `Age` are two completely different variables.
- You cannot use Python's reserved keywords, such as `if`, `for`, `class`, or `def`.

Beyond those rules, Python programmers follow a few conventions that make code easier to read:

- Use **snake_case** (all lowercase with underscores between words), such as `total_price` rather than `totalPrice` or `TotalPrice`.
- Pick descriptive names like `minutes_per_hour` instead of vague abbreviations like `mph` or `x`.
- Avoid reusing the names of built-in Python functions and types, such as `list`, `sum`, `str`, or `max`. Python will let you overwrite them, and then those built-ins will stop working properly later in your program.

### Reassigning a variable

A variable holds one value at a time. Assigning a new value replaces whatever was stored there before:

```python
score = 10
score = 20
print(score)   # 20
```

Because Python always evaluates the right side *before* updating the name on the left, you can update a variable based on its own current value:

```python
score = 10
score = score + 5
print(score)   # 15
```

In maths, `x = x + 5` makes no sense. In Python, it simply means "read the current value of `score` (`10`), add `5` to get `15`, and store `15` back into `score`".

Updating a variable like this is so common that Python has a shorthand called **augmented assignment**:

```python
score = 10
score += 5     # same as score = score + 5
print(score)   # 15
```

The same shorthand works for subtraction (`-=`), multiplication (`*=`), and division (`/=`).

## 2. Data types

Open [`types.py`](/code/01-values-and-variables/types.py) to experiment with types directly.

Every value in Python has a **type**, which tells Python what kind of data it is and what operations are allowed on it. Four basic types cover almost everything you need at the start:

```python
age = 25              # int (integer, a whole number)
height = 1.75         # float (floating-point number, with a decimal point)
name = "Ada"          # str (string, a sequence of text characters)
is_student = True     # bool (boolean, either True or False)
```

Notice that booleans are capitalised: `True` and `False`. Writing lowercase `true` or `false` causes a `NameError` because Python treats them as undefined variable names.

### Checking a value's type with `type()`

Whenever you are unsure what type a value has, wrap it in `type()` and print it:

```python
print(type(2))        # <class 'int'>
print(type(2.0))      # <class 'float'>
print(type("2"))      # <class 'str'>
```

The word inside the quotes (`int`, `float`, `str`) is the type. Look closely at those three lines: the whole number `2`, the decimal number `2.0`, and the quoted text `"2"` are three completely different types in Python, even though they look similar on paper.

### Mixing types and concatenation

What an operator like `+` does depends on the types of the values you give it:

```python
print(2 + 3)          # 5    (two ints produce an int)
print(2 + 3.0)        # 5.0  (mixing an int and a float produces a float)
print("2" + "3")      # 23   (two strings are joined together)
```

Joining two strings together with `+` is called **concatenation**. Python does not do maths on strings; it simply glues `"2"` and `"3"` end to end to make `"23"`.

If you try to combine a string and a number with `+`, Python raises a `TypeError`:

```python
print("2" + 3)        # TypeError: can only concatenate str (not "int") to str
```

Python refuses to guess whether you meant `"23"` (concatenation) or `5` (addition), so it stops and asks you to be explicit. If you genuinely want to glue a number onto a string with `+`, you can convert the number to text first using `str()`:

```python
print("Age: " + str(25))   # Age: 25
```

In a moment, you will see a cleaner way to mix text and numbers using f-strings.

## 3. Arithmetic

Open [`arithmetic.py`](/code/01-values-and-variables/arithmetic.py) to try out all of Python's arithmetic operators:

```python
print(10 + 3)    # 13                  addition
print(10 - 3)    # 7                   subtraction
print(10 * 3)    # 30                  multiplication
print(10 / 3)    # 3.3333333333333335  division (always returns a float)
print(10 // 3)   # 3                   floor division (whole number quotient)
print(10 % 3)    # 1                   modulo (remainder after division)
print(10 ** 3)   # 1000                exponentiation (10 to the power of 3)
```

Three details here are worth remembering right away.

### Regular division (`/`) always returns a `float`

Even when one number divides evenly into another, `/` produces a `float`:

```python
print(10 / 2)    # 5.0, not 5
```

If you specifically want a whole number result, use floor division (`//`), which asks how many whole times the second number fits into the first and drops any remainder.

### Floor division (`//`) and modulo (`%`) in practice

Floor division (`//`) and modulo (`%`) pair together constantly in real programs. Modulo gives you the remainder left over after division, which turns out to be useful for two classic patterns:

- **Checking whether a number is even or odd.** Even numbers divide by `2` with no remainder (`10 % 2` is `0`), while odd numbers leave a remainder of `1` (`11 % 2` is `1`).
- **Splitting a total into larger and smaller units.** Converting minutes into hours and leftover minutes, or seconds into hours, minutes, and seconds, uses `//` for the whole units and `%` for what remains:

```python
minutes = 137
print(minutes // 60)   # 2 hours
print(minutes % 60)    # 17 leftover minutes
```

### Operator precedence

Just like in maths, Python follows **operator precedence** rules: exponentiation (`**`) runs first, then multiplication and division (`*`, `/`, `//`, `%`) from left to right, and finally addition and subtraction (`+`, `-`).

```python
print(2 + 3 * 4)      # 14 (multiplication happens first)
print((2 + 3) * 4)    # 20 (parentheses override the default order)
```

Whenever an expression looks even slightly ambiguous, add parentheses to make your intent unmistakable. Extra parentheses never hurt, and they prevent subtle arithmetic bugs.

### Very large integers and decimal quirks

Python integers can grow arbitrarily large without overflowing (try `print(2 ** 100)` to see it in action). Floats, however, cannot represent every decimal fraction with perfect precision in binary:

```python
print(0.1 + 0.2)      # 0.30000000000000004
```

You do not need to worry about the underlying binary details yet. Just keep in mind that tiny trailing digits like this are normal for floats, which is why we format floats when displaying them and avoid checking floats for exact equality.

## 4. Formatting output with f-strings

Open [`fstrings.py`](/code/01-values-and-variables/fstrings.py).

Earlier, you saw that concatenating strings and numbers with `+` and `str()` gets clumsy quickly:

```python
name = "Ada"
age = 36
print("My name is " + name + " and I am " + str(age))
```

Python's **f-strings** (formatted string literals) solve this cleanly. Put the letter `f` directly before the opening quote, and place any variable name inside curly braces `{ }`:

```python
name = "Ada"
age = 36
print(f"My name is {name} and I am {age}")
```

Python evaluates whatever is inside the braces, converts it to text automatically, and inserts it into the string.

### Expressions inside braces

You are not limited to bare variable names inside `{ }`. Any valid Python expression works:

```python
price = 20
quantity = 3
print(f"{quantity} items at {price} dollars each is {price * quantity} dollars")
print(f"Half of 100 is {100 / 2}")
```

### Controlling decimal places

To round a float to a fixed number of decimal places when printing, add a format specifier like `:.2f` after the value inside the braces:

```python
price = 19.9876
print(f"{price:.2f}")   # 19.99
print(f"{price:.1f}")   # 20.0
print(f"{price:.0f}")   # 20
```

Here `.2f` means "format as a fixed-point decimal with 2 digits after the decimal point". This is especially handy for money, temperatures, and averages so your output reads `19.99` instead of `19.987600000000001`.

### Three common f-string mistakes

- **Putting a space after the `f`.** Writing `f "hello"` is a `SyntaxError`; the `f` must touch the opening quote.
- **Forgetting the `f`.** Writing `print("My name is {name}")` prints the literal text `My name is {name}` without replacing `{name}`.
- **Forgetting the braces.** Writing `print(f"My name is name")` produces no error at all; it silently prints `My name is name`.

## 5. Putting it together

Here is a small receipt program that combines variables, arithmetic, and formatted f-strings:

```python
item = "coffee"
price = 4.5
quantity = 3
total = price * quantity

print(f"{quantity} x {item}")
print(f"Total: {total:.2f}")
```

Try running this yourself, then change `quantity` to `5` and watch the total update automatically. As a quick extra step, try adding a `tax_rate = 0.15` variable and printing the final total including tax.

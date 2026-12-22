---
title: Unit 02 — Text and input
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`input_demo.py`](/code/02-text-and-input/input_demo.py), [`strings.py`](/code/02-text-and-input/strings.py), [`methods.py`](/code/02-text-and-input/methods.py), [`conversation.py`](/code/02-text-and-input/conversation.py)

**Prerequisites:** Unit 01 (variables, basic types, arithmetic, and f-strings).

So far, every value in your programs has been written directly into the source code. To change a price or a temperature, you had to edit the file and run it again. In this unit, you will ask the user for input while the program is running, convert that input to numbers when needed, and inspect and transform text using Python's string operations.

## 1. Getting input from the user

The built-in `input()` function pauses your program, prints a prompt message, waits for the user to type something and press Enter, and returns whatever they typed:

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

Notice the trailing space inside `"What is your name? "`. Without it, whatever the user types sits right up against the question mark and looks cramped.

Because `input()` returns a value, you need to store it in a variable if you want to use it. If you write `input("What is your name? ")` on its own without `name =`, Python still asks the question and waits for Enter, then immediately discards the answer.

The prompt argument is technically optional (`input()` works with nothing inside the parentheses), but always include a clear prompt so the person running your program knows what you are waiting for.

## 2. `input()` always returns a string

Open [`input_demo.py`](/code/02-text-and-input/input_demo.py) and look at what happens when you try to do arithmetic on user input:

```python
age = input("How old are you? ")
print(f"Next year you will be {age + 1}")
```

Even if you type `25`, this crashes with:

```text
TypeError: can only concatenate str (not "int") to str
```

If you check `print(type(age))`, Python prints `<class 'str'>`. Everything typed at a keyboard arrives as a sequence of characters: typing `25` gives Python the string `"25"`, not the integer `25`. Because `"25"` is a `str`, Python refuses to add the `int` `1` to it.

### Converting between types

To use user input in arithmetic, convert it explicitly with `int()` (for whole numbers) or `float()` (for numbers that may contain a decimal point):

```python
age_text = input("How old are you? ")
age = int(age_text)
print(f"Next year you will be {age + 1}")
```

Writing this in two lines makes debugging easier because you can print `age_text` before the conversion if anything goes wrong. Once you are comfortable with it, you can also combine both steps on one line:

```python
age = int(input("How old are you? "))
```

Here are the three basic conversion functions and how they behave on different inputs:

```python
int("25")       # 25
int(" 25 ")     # 25   (leading and trailing spaces are ignored)
int("-25")      # -25
float("1.75")   # 1.75
float("25")     # 25.0
str(25)         # "25"
```

Watch out for inputs that cannot be converted cleanly:

```python
int("hello")    # ValueError: invalid literal for int()
int("1.75")     # ValueError: int() will not silently drop decimals
int("2.0")      # ValueError: still a decimal string, even with .0
int("")         # ValueError: empty string is not a number
```

That second case surprises almost everyone at first. `int()` refuses to silently round or truncate a decimal string like `"1.75"`. Whenever the user might type a decimal number, convert with `float()` instead. (If someone types nonsense like `"hello"`, let the `ValueError` happen for now; you will learn how to catch and handle invalid input cleanly in Unit 05.)

## 3. Indexing, slicing, and repeating strings

Open [`strings.py`](/code/02-text-and-input/strings.py) to try these out.

A string is an ordered sequence of characters. You can measure its length with `len()`, grab individual characters by **index** (position), or extract a sub-string with a **slice**.

### Zero-based indexing

Python starts counting positions at `0`, not `1`. Negative indices count backwards from the end of the string, with `-1` being the last character:

```python
word = "Python"
# Index:     0  1  2  3  4  5
# Negative: -6 -5 -4 -3 -2 -1

print(len(word))    # 6
print(word[0])      # P
print(word[5])      # n
print(word[-1])     # n
print(word[-2])     # o
```

Because indices start at `0`, the last valid positive index is `len(word) - 1`. Asking for `word[6]` raises an `IndexError`.

### Slicing strings

Slicing extracts a range of characters using `word[start:stop]`. Just as you will see again with lists in Unit 06, **`start` is inclusive and `stop` is exclusive**, meaning Python includes the character at `start` and stops right before `stop`:

```python
word = "Python"

print(word[0:3])      # Pyt   (indices 0, 1, 2)
print(word[2:5])      # tho   (indices 2, 3, 4)
print(word[:3])       # Pyt   (omitting start begins at index 0)
print(word[3:])       # hon   (omitting stop runs to the end)
print(word[1:1])      # ""    (empty string)
print(word[0:100])    # Python (out-of-bounds slices clamp without error)
```

Notice that last line: while a single out-of-range index like `word[100]` raises an `IndexError`, a slice that extends past the end of the string simply stops at the end and never raises an error.

### Repeating strings

Multiplying a string by an integer repeats it that many times, which is handy for dividers and simple formatting:

```python
print("=" * 20)    # ====================
print("ha" * 3)    # hahaha
```

### Strings are immutable

Once a string is created, you cannot change individual characters inside it:

```python
word = "Python"
# word[0] = "J"     # TypeError: 'str' object does not support item assignment
```

Strings are **immutable** (cannot be modified in place). If you want a modified version of a string, you build a new string instead:

```python
word = "J" + word[1:]
print(word)         # Jython
```

This same immutability rule explains how string methods behave next.

## 4. String methods

Open [`methods.py`](/code/02-text-and-input/methods.py).

A **method** is a function that belongs to a particular value and is called with a dot after that value, such as `name.upper()`.

Because strings are immutable, string methods **never change the original string**. Instead, they return a brand-new string:

```python
name = "ada lovelace"
name.upper()
print(name)             # still "ada lovelace"

name = name.upper()
print(name)             # ADA LOVELACE
```

If you want to keep the transformed string, you must assign the returned value to a variable (or pass it directly to `print()`).

### Cleaning and transforming text

These are the string methods you will reach for constantly:

```python
text = "  Hello World  "

print(text.strip())                     # "Hello World"  (removes leading/trailing whitespace)
print(text.lower())                     # "  hello world  "
print(text.upper())                     # "  HELLO WORLD  "
print("ada lovelace".title())           # "Ada Lovelace"
print("ada lovelace".capitalize())      # "Ada lovelace"
print(text.replace("World", "Python"))  # "  Hello Python  "
```

Pairing `.strip()` with `input()` is one of the best habits you can build early. Users often type an accidental trailing space (`"yes "` instead of `"yes"`), which looks identical when printed normally but fails an exact equality check in Unit 03.

If a string looks right when printed but behaves unexpectedly, use `repr()` to print it with quotes so any hidden spaces become immediately visible:

```python
answer = "yes "
print(answer)          # yes
print(repr(answer))    # 'yes '
```

Calling `input("Continue? ").strip()` cleans off those stray spaces before they ever cause trouble.

### Splitting and joining

`split()` breaks a string into a **list** of smaller strings (a collection of values kept in order inside square brackets `[]`, which you will study in detail in Unit 06). With no arguments, it splits on any whitespace; with a separator argument, it splits on that separator:

```python
sentence = "the quick brown fox"
words = sentence.split()
print(words)              # ['the', 'quick', 'brown', 'fox']
print(len(words))         # 4
print(words[0])           # the
print(words[1][0])        # q  (first character of the second word)

data = "10,20,30"
print(data.split(","))    # ['10', '20', '30']
```

Look closely at `words[1][0]` above: `words[1]` selects the second string (`"quick"`), and `[0]` selects the first character of that string (`"q"`).

`join()` does the reverse, combining a list of strings back into one string with a separator between each pair:

```python
words = ["the", "quick", "brown", "fox"]
print(" ".join(words))     # the quick brown fox
print("-".join(words))     # the-quick-brown-fox
print(", ".join(words))    # the, quick, brown, fox
```

Notice the order in `join()`: the separator string goes *before* the dot, and the list goes *inside* the parentheses. That feels backwards to most people at first, so double-check it the first few times you write it.

### Inspecting strings

You can also ask questions about a string's contents:

```python
text = "hello world"

print(text.startswith("hello"))   # True
print(text.endswith("world"))     # True
print(text.count("l"))            # 3
print(text.find("world"))         # 6 (index where "world" starts, or -1 if not found)
print("world" in text)            # True
print("xyz" in text)              # False
```

When you only want to know whether a substring appears inside a string, prefer `"world" in text` over `find()`. It reads naturally and avoids `find()`'s `-1` return value (which can be confused with a negative index).

### Chaining methods

Because each string method returns a new string, you can chain multiple methods together from left to right:

```python
messy = "  HELLO world  "
clean = messy.strip().lower().title()
print(clean)   # Hello World
```

Python evaluates a chain strictly from left to right: `strip()` runs first, `lower()` runs on the stripped string, and `title()` runs on the lowercased string. Changing the order can change the result (for example, `.title().lower()` ends up all lowercase).

## 5. Putting it together

Open [`conversation.py`](/code/02-text-and-input/conversation.py) to see a complete interactive script using input, conversion, and string methods:

```python
name = input("What is your name? ").strip()
birth_year = int(input("What year were you born? "))

age = 2026 - birth_year

print(f"Hello {name.title()}!")
print(f"You will turn {age} this year.")
```

Whenever you collect input from a user, pause and ask one question: does this value stay as text, or do I need to convert it to an `int` or `float` for calculations? Answering that question up front prevents the most common beginner bugs in Python.

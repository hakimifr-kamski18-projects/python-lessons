---
title: Python basics, one page
---

Keep this reference open while you work through the exercises, and aim to rely on it less each week as the patterns become familiar.

## Values and types

Every value in Python has a type that determines what you can do with it.

```python
25            # int      whole number
1.75          # float    number with a decimal point
"hello"       # str      string of text, in quotes
True          # bool     boolean, True or False (capitalised)
None          # NoneType represents the absence of a value

print(type(25))     # shows the type: <class 'int'>
str(25)             # "25"   converts a number into a string
```

Keep in mind that `"25"` is a string and `25` is an integer. Mixing up text and numbers is the single most common source of beginner bugs.

When Python checks a value inside an `if` condition, some values count as `False`. Those values are `0`, `0.0`, `""` (an empty string), `[]` (an empty list), `{}` (an empty dictionary), and `None`. Almost everything else counts as `True`. Programmers call these falsy and truthy values.

## Variables

```python
age = 25          # stores 25 in the variable age
age = age + 1     # evaluates the right side first, then updates age
age += 1          # the same thing, written more concisely
age -= 1          # also *=, /=, and //=
```

Variable names can contain letters, digits, and underscores, but they cannot start with a digit. Names are case sensitive, so `Age` and `age` are two different variables. Use lowercase words separated by underscores, and pick names that describe what the variable holds.

## Arithmetic

```python
10 + 3      # 13
10 - 3      # 7
10 * 3      # 30
10 / 3      # 3.333...   normal division always produces a float
10 // 3     # 3          floor division, how many whole times it fits
10 % 3      # 1          modulo, the remainder after division
10 ** 3     # 1000       exponentiation (to the power of)
9 ** 0.5    # 3.0        square root

(2 + 3) * 4    # 20   use parentheses whenever there is any doubt
2 + 3 * 4      # 14   ** first, then * / // %, then + - left to right

round(3.14159, 2)    # 3.14
abs(-3)              # 3
```

The modulo operator `%` is especially handy for checking whether a number is even or odd (`n % 2 == 0`) and for splitting quantities like total minutes into hours and remaining minutes.

## Strings

```python
name = "Ada"
f"Hello {name}"          # f-string: inserts values into text (the f is required)
f"{price:.2f}"           # formats a float to two decimal places
f"[{value:>5}]"          # right-aligns in a width of 5
f"[{name:<5}]"           # left-aligns in a width of 5

"Age: " + str(25)        # "Age: 25"   + concatenates strings (both sides must be str)
"=" * 10                 # "==========" repeats the string
"a\tb"                   # \t is a tab character
"line one\nline two"     # \n starts a new line

len(name)                # 3
name[0]                  # "A"     first character (indices start at 0)
name[-1]                 # "a"     last character

name.upper()             # "ADA"   returns a new string
name.lower()             # "ada"
name.strip()             # removes whitespace from both ends
name.strip(".,!?")       # removes any of those characters from both ends
name.title()             # capitalises the first letter of each word
name.replace("A", "B")   # "Bda"
name.count("a")          # 1       counts how many times a substring appears
name.isalpha()           # True    all characters are letters
"123".isdigit()          # True    all characters are digits
name.startswith("A")     # True
name.split()             # splits on whitespace and returns a list of strings
" ".join(words)          # joins a list of strings with a space between them
"x" in name              # False

name.strip().lower()     # method chaining works from left to right
```

A method is a function that belongs to a value and is called after a dot, such as `name.upper()`. Because strings are immutable, string methods never change the original string. They always return a new string, so if nothing seems to have happened, check whether you forgot to assign the return value back to a variable.

## Input and output

```python
name = input("Name? ")           # always returns a string
age = int(input("Age? "))        # convert to an integer yourself
price = float(input("Price? "))  # int() refuses decimals, so use float()

print("a", "b", "c")                 # a b c
print("a", "b", "c", sep="-")        # a-b-c
print("one", end="")                 # stays on the same line
print(" two")                        # one two
```

Whatever a user types into `input()` comes back as a string, even if they type `25`. Trying to compute `"5" + 5` raises a `TypeError` because Python will not add a string and an integer. Calling `.strip()` on user input removes accidental leading or trailing spaces, and `.lower()` lets you compare answers without worrying about capitalisation.

## Comparisons and logic

```python
=       assignment: stores a value in a variable
==      equality check: asks whether two values are equal

5 > 3      5 < 3      5 >= 5      5 <= 4      5 != 3

and     both conditions must be True
or      at least one condition must be True
not     flips True to False and False to True

0 <= x <= 10            # chained comparison for a range
"a" in "cat"            # True
```

Be careful with conditions like `if answer == "yes" or "y"`, which is always `True`. Python evaluates `answer == "yes"` first, and then evaluates `"y"` on its own. Because a non-empty string is truthy, the `or` expression always succeeds. Write `if answer == "yes" or answer == "y":` or `if answer in ["yes", "y"]:` instead.

## Decisions

```python
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
```

Both the colon at the end of the condition and the indentation underneath are required, because indentation is how Python knows which lines belong inside each block. Always use four spaces per level rather than tabs.

Only the first matching branch runs, so put the strictest or most specific condition first. You can also nest an `if` statement inside another `if` statement by indenting the inner block four more spaces.

## Loops

```python
for i in range(5):          # 0, 1, 2, 3, 4 (stops before the end value)
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5
for i in range(0, 10, 2):   # 0, 2, 4, 6, 8
for i in range(5, 0, -1):   # 5, 4, 3, 2, 1
list(range(3))              # [0, 1, 2]   turns a range into a list to inspect it

for item in my_list:        # iterate directly over the items of a list
    print(item)

for letter in "hi":         # iterate over each character of a string
    print(letter)

for i in range(len(items)): # when you need the index as well
    print(i, items[i])

for i, item in enumerate(items, start=1):   # index and item together
    print(i, item)

for a, b in zip(list_a, list_b):            # iterate over two lists side by side
    print(a, b)

while count < 10:           # repeat while a condition stays True
    count += 1

while True:                 # repeat until a break condition is met
    text = input("Command? ")
    if text == "q":
        break

break        # exit the loop immediately
continue     # skip the rest of this iteration and move to the next one
```

A loop inside another loop is called a nested loop. For every single iteration of the outer loop, the inner loop runs all the way through.

One of the most common loop patterns is the accumulator pattern, where a variable starts at an initial value and gets updated on every iteration.

```python
total = 0
for number in numbers:
    total += number
```

When a loop does not behave the way you expect, trace it by hand on paper with one column for each variable and one row for each iteration. If a `while` loop never stops, click the Stop button in your editor or press `Ctrl+C` in a terminal. Seeing `KeyboardInterrupt` is completely normal and just means you stopped the program.

## Exceptions

An exception is an error that happens while a program is running. You can catch and handle it with `try` and `except` so your program recovers instead of crashing.

```python
try:
    number = int(input("Number? "))
except ValueError:                    # catches only ValueError
    print("That was not a number")
```

Always name the specific exception type you expect, and keep the `try` block as small as possible. Never write a bare `except:`, because it catches everything, including typos and bugs in your own code.

You can catch multiple exception types together as a tuple, bind the exception object to a variable with `as`, and optionally include `else` and `finally` blocks.

```python
try:
    result = 100 / int(input("Number? "))
except (ValueError, ZeroDivisionError) as error:
    print(f"That did not work: {error}")
else:
    print(result)             # runs only if the try block succeeded
finally:
    print("Done")             # runs every time, whether an exception occurred or not
```

You can also trigger an exception yourself with `raise` when a value breaks a rule your code depends on.

```python
age = int(input("Age? "))
if age < 0:
    raise ValueError("age cannot be negative")
```

Combining `while True` with `try` and `except` gives you a validation loop that keeps asking until the user enters a valid value. The `break` only runs if `int()` succeeds.

```python
while True:
    try:
        age = int(input("Age? "))
        break
    except ValueError:
        print("Not a whole number, try again")

print(f"Next year you will be {age + 1}")
```

While `"42".isdigit()` works for positive whole numbers, it returns `False` for negative numbers like `"-5"`, so `try` and `except ValueError` is the more reliable way to validate integer input. Inside a function, `return` exits both the loop and the function at once.

```python
def get_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Not a number, try again")
```

## Lists

```python
items = [1, 2, 3]
items[0]              # 1     first item (indices start at 0)
items[-1]             # 3     last item
items[0] = 99         # replaces the item at index 0 (lists are mutable)
len(items)
sum(items)            # also min() and max()

items.append(4)       # adds 4 to the end
items.insert(0, 9)    # inserts 9 at index 0
items.remove(3)       # removes the first occurrence of 3
items.pop()           # removes and returns the last item
items.pop(0)          # removes and returns the item at index 0
items.sort()          # sorts the list in place
items.sort(reverse=True)
items.reverse()       # reverses the list in place (does not sort)
sorted(items)         # returns a new sorted list without changing the original
sorted(words, key=len)     # sorts by length using a key function
sorted(words, reverse=True)

3 in items
items.count(3)        # counts how many times 3 appears
items.index(3)        # returns the index of the first 3
```

Unlike strings, lists are mutable, so list methods like `append()` and `sort()` modify the list in place and return `None`. Writing `items = items.append(4)` is a common bug that replaces your list with `None`.

Assigning `b = a` does not copy a list. It creates a second name (an alias) pointing to the exact same list, so changing one changes the other. Use `b = a[:]` or `b = list(a)` when you need an independent copy.

A list can contain other lists. When you sort a list of lists, Python compares them by their first item first.

```python
pairs = [[95, "Grace"], [88, "Ada"]]
pairs[0]              # [95, "Grace"]
pairs[0][1]           # "Grace"
sorted(pairs)         # [[88, "Ada"], [95, "Grace"]]
```

## Slicing

Slicing extracts a portion of any sequence, including strings, lists, and tuples, and returns a new sequence of the same type. The full syntax is `sequence[start:stop:step]`.

`start` is inclusive and `stop` is exclusive, meaning the slice includes the item at `start` and stops just before `stop`. Any of the three parts can be omitted.

```python
letters = ["a", "b", "c", "d", "e", "f"]
word = "Python"

letters[1:4]          # ["b", "c", "d"]     from index 1 up to (not including) 4
letters[:3]           # ["a", "b", "c"]     omit start to begin at index 0
letters[3:]           # ["d", "e", "f"]     omit stop to go all the way to the end
letters[:]            # ["a", "b", "c", "d", "e", "f"]  shallow copy of the whole list
word[0:100]           # "Python"            out-of-range slice endpoints never raise IndexError

# Negative indices count backwards from the end (-1 is the last item)
letters[-3:]          # ["d", "e", "f"]     last three items
letters[:-2]          # ["a", "b", "c", "d"] everything except the last two items
letters[-4:-1]        # ["c", "d", "e"]     from 4th-from-end up to (not including) last

# Step controls the stride between items
letters[::2]          # ["a", "c", "e"]     every second item
letters[1:6:2]        # ["b", "d", "f"]     from index 1 to 6, stepping by 2

# A negative step walks backwards from right to left
letters[4:1:-1]       # ["e", "d", "c"]     starts at index 4, stops before index 1
letters[::-2]         # ["f", "d", "b"]     every second item in reverse
letters[::-1]         # ["f", "e", "d", "c", "b", "a"]  reverses the list
word[::-1]            # "nohtyP"            reverses the string
```

When you use a negative step, `start` should be further right than `stop` (or omitted so Python starts from the end). If you use a negative step with `start` to the left of `stop`, such as `letters[1:4:-1]`, you get an empty slice `[]`.

## Dictionaries

```python
scores = {"Ada": 88, "Grace": 95}

scores["Ada"]              # 88   raises KeyError if the key is missing
scores.get("Bob")          # None instead of raising KeyError
scores.get("Bob", 0)       # returns 0 as a default if "Bob" is missing

scores["Alan"] = 72        # adds a new key-value pair (or updates an existing one)
del scores["Alan"]         # removes the key and its value
"Ada" in scores            # True   checks the keys, not the values

for key in scores: ...
for value in scores.values(): ...
for key, value in scores.items(): ...      # most common way to iterate over a dict

len(scores)
sorted(scores)             # returns the keys in sorted order
copy = dict(scores)        # creates a real copy (b = a only makes an alias)
```

Remember that `88 in scores` evaluates to `False` because `in` checks dictionary keys, and `88` is a value. Use `88 in scores.values()` if you need to check values.

Counting how many times each item appears is a classic dictionary pattern.

```python
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
```

Grouping items into a dictionary of lists follows a similar idea. Create the empty list the first time you see a key, then append to it.

```python
groups = {}
for word in words:
    letter = word[0]
    if letter not in groups:
        groups[letter] = []
    groups[letter].append(word)
```

Dictionaries can also hold other dictionaries as values.

```python
grades = {"Ada": {"maths": 90, "art": 75}}
grades["Ada"]["maths"]     # 90
```

## Tuples

```python
point = (3, 4)          # ordered like a list, but immutable
single = (5,)           # a one-item tuple requires a trailing comma
x, y = point            # unpacking into separate variables
a, b = b, a             # swapping two variables without a temporary variable

for name, score in [("Ada", 88), ("Grace", 95)]:   # unpacking inside a loop
    print(name, score)
```

When a function returns several values separated by commas, Python packs them into a tuple for you.

Choosing between the three main collections comes down to how you plan to use the data. Use a list when you have an ordered collection that will grow or change over time. Use a dictionary when you want to look up values by a meaningful key. Use a tuple when you have a fixed group of values that belong together and should not be modified, like `(x, y)` coordinates.

## Functions

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

result = greet("Ada")
print(greet("Ada", "Hi"))
```

A `def` statement only defines the function. Nothing inside it runs until you call it with parentheses, such as `greet("Ada")`. Writing `greet` without parentheses refers to the function object itself rather than calling it.

`print` displays text for a human to read, while `return` hands a value back to the caller so the rest of your program can use it. If you forget `return`, the function automatically returns `None`, which often shows up later as a `TypeError` or `AttributeError` on `NoneType`. As soon as a `return` statement executes, the function ends immediately and any lines below it are skipped.

One function can call another as long as the second function has been defined by the time the call runs. Parameters and variables created inside a function have local scope, meaning they only exist inside that function. Parameters with default values must come after parameters without defaults, so `def f(a=1, b):` is a `SyntaxError`. Passing the wrong number of arguments raises a `TypeError`.

Give functions clear names that describe what they do. Functions that answer a yes-or-no question, like `is_even(n)`, should return `True` or `False` rather than printing.

## Files

```python
with open("data.txt") as file:
    for line in file:
        print(line.strip())

with open("out.txt", "w") as file:      # "w" overwrites the file if it exists
    file.write("hello\n")               # write() does not add a newline automatically

with open("log.txt", "a") as file:      # "a" appends to the end of the file
    file.write("another line\n")
```

Each line you read from a file still has its trailing newline character (`\n`), which is why you will see extra blank lines when printing unless you call `.strip()`. Everything read from a file is a string, just like `input()`, so convert numbers with `int()` or `float()` when you need to do arithmetic.

## Modules

```python
import random
random.randint(1, 6)        # random integer from 1 to 6, both ends included
random.choice(["a", "b"])   # picks one item from a sequence
random.shuffle(items)       # shuffles the list in place
random.sample(items, 3)     # picks 3 distinct items without modifying the list
random.uniform(1, 2)        # random float between 1 and 2
random.seed(1)              # makes random results repeatable across runs

from math import sqrt      # imports a single name directly
import random as rnd       # imports a module under an alias
import math
math.pi                    # 3.14159...
math.floor(2.7)            # 2

import datetime
now = datetime.datetime.now()
now.strftime("%A %d %B %Y")    # formats a date as text, e.g. "Monday 12 October 2026"
start = datetime.datetime(2025, 1, 10)
(now - start).days             # whole days between two dates

import json
json.dump(data, file)      # saves a Python structure as JSON
data = json.load(file)     # loads JSON back into Python values
```

Some of the most useful standard library modules to know are `random`, `math`, `datetime`, `statistics`, `string`, `time`, and `json`. Avoid `from module import *`, because it dumps unknown names into your file and makes it hard to tell where anything came from.

Any `.py` file you write is also a module. If `my_tools.py` sits in the same folder as your program, `import my_tools` runs it and lets you call `my_tools.double(5)`. Wrap code that should only run when you execute the file directly inside an `if __name__ == "__main__":` guard so importing the file does not trigger it.

```python
def double(n):
    return n * 2

if __name__ == "__main__":
    print(double(4))       # runs only when this file is executed directly
```

## Classes

A class defines your own custom type of value, bundling data (attributes) and behaviour (methods) together. An object created from a class is called an instance.

```python
class BankAccount:
    def __init__(self, owner, balance=0):   # runs when a new instance is created
        self.owner = owner                  # instance attribute
        self.balance = balance

    def deposit(self, amount):              # method
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("not enough money")
        self.balance -= amount

    def __str__(self):                      # controls what print() displays
        return f"{self.owner} has {self.balance}"

account = BankAccount("Ada")     # creates an instance
account.deposit(50)
print(account.balance)           # 50
print(account)                   # Ada has 50
```

Every method takes `self` as its first parameter, which refers to the instance the method was called on. Inside a class, always attach attributes to `self`, like `self.balance`. If you leave off `self.`, you only create a temporary local variable that disappears when the method finishes. Remember to call methods with parentheses, like `account.deposit(50)`, or nothing runs.

Instances can be stored in lists and dictionaries just like any other value.

```python
accounts = [BankAccount("Ada", 20), BankAccount("Grace", 75)]
for item in accounts:
    print(item)
```

Use a dictionary when you just have simple key-value data. Use a class when your data has clear behaviour and rules attached to it, such as `deposit` and `withdraw`.

## Inheritance

A child class is built on top of a parent class. It inherits all of the parent's attributes and methods, and it can add new ones or override existing ones.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def __str__(self):
        return f"{self.name} says {self.speak()}"

class Dog(Animal):                    # Dog inherits from Animal
    def speak(self):                  # overrides Animal.speak()
        return "Woof"

class Cat(Animal):
    def __init__(self, name, indoor):
        super().__init__(name)        # runs Animal.__init__ first
        self.indoor = indoor

    def speak(self):
        return "Meow"

pets = [Dog("Rex"), Cat("Tom", True)]
for pet in pets:
    print(pet)                        # Rex says Woof, then Tom says Meow

print(isinstance(pets[0], Dog))       # True
print(isinstance(pets[0], Animal))    # True, because a Dog is an Animal
print(isinstance(pets[0], Cat))       # False
```

Use inheritance only when an "is a" relationship genuinely holds, like "a Dog is an Animal". When the relationship is "has a", like "a Car has an Engine", give the class an attribute instead of inheriting.

## Common errors

```
SyntaxError        the file is not valid Python, so nothing ran
IndentationError   the spacing at the start of a line is wrong
NameError          a name does not exist, usually a typo or wrong capitalisation
TypeError          wrong type of value for the operation, like "5" + 5
ValueError         right type, invalid content, like int("hello")
KeyError           a dictionary key does not exist
IndexError         a list or string index is out of range
AttributeError     a value does not have that method or attribute
FileNotFoundError  the file is not where Python is looking
ZeroDivisionError  attempted to divide by zero
```

You can read more about each of these, including examples and fixes, on the [errors reference page](/cheat-sheets/errors/).

## Five habits that save hours

1. Read error tracebacks from the bottom up, out loud. The last line tells you what went wrong, and the `File ... line N` line above the code snippet tells you where.
2. Print values whenever you are unsure what a variable holds. Using `print(repr(x))` reveals quotes and hidden spaces.
3. Run your code frequently in small steps instead of writing fifty lines before testing.
4. When a bug makes no sense, check the type with `print(type(x))`.
5. Choose clear, descriptive names like `total_price` instead of cryptic abbreviations like `tp`.

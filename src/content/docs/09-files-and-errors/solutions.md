---
title: Unit 09 Solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 9.1 Predict the output

`test.txt` contains only `two` followed by a newline. Opening a file in `"w"` mode wipes its existing contents immediately, so the second `with` block erases `"one\n"` before writing `"two\n"`.

### 9.2 Predict the output

`test.txt` contains `one` on the first line and `two` on the second line. Append mode `"a"` adds to the end of the file without wiping what was already there, which is the key difference from 9.1.

### 9.3 What error?

| Code | Exception |
| --- | --- |
| opening a missing file | `FileNotFoundError` |
| `file.write(42)` | `TypeError` (only strings can be written to a text file) |
| `int("hello")` | `ValueError` (right type, invalid content) |
| `100 / 0` | `ZeroDivisionError` |

Notice how `FileNotFoundError` names the exact path Python looked for, which usually points straight to a typo or the wrong working directory.

### 9.4 Predict the output

```
B
C
```

`int("hello")` raises a `ValueError` immediately, skipping `print("A")`. The `except ValueError:` block catches it and prints `B`, and then execution continues normally after the `try`/`except` block to print `C`.

### 9.5 Predict the output

```
A
C
```

Because `int("5")` succeeds, `print("A")` runs, the `except` block is skipped, and execution continues to print `C`. Comparing 9.4 and 9.5 side by side shows that the code after `try`/`except` runs in both cases.

---

## Core

### 9.6 Count things in a file

```python
with open("sample.txt") as file:
    text = file.read()

# splitlines() ignores a trailing newline at the end of the file,
# whereas split("\n") would produce an extra empty string.
lines = text.splitlines()
words = text.split()

print(f"Lines: {len(lines)}")
print(f"Words: {len(words)}")
print(f"Characters: {len(text)}")
```

For [`sample.txt`](/code/09-files-and-errors/sample.txt), this reports 5 lines, 29 words, and 146 characters.

Both `text.splitlines()` and iterating `for line in file:` give `5` lines, whereas `text.split("\n")` gives `6` because the file ends with a trailing newline that leaves an empty string at the end of the list. Similarly, `len(text)` is `146` including newline characters (`145` if you strip the trailing newline). Checking a small file by hand makes these subtle edge cases obvious.

### 9.7 Write a file

```python
things = []

for i in range(5):
    things.append(input(f"Favourite thing {i + 1}: ").strip())

with open("favourites.txt", "w") as file:
    for thing in things:
        file.write(thing + "\n")

print()
with open("favourites.txt") as file:
    for i, line in enumerate(file, start=1):
        print(f"{i}. {line.strip()}")
```

Using `"w"` makes each run replace the file so it always contains the five items just entered. If you instead wanted every run to add five more items to the list, you would switch the mode to `"a"`.

### 9.8 A log file

```python
import datetime

now = datetime.datetime.now()
message = input("What happened? ").strip()

with open("log.txt", "a") as file:
    file.write(f"{now} - {message}\n")

print("Logged.")
```

Append mode `"a"` ensures each run adds a new timestamped line without losing earlier entries. `datetime.datetime.now()` includes microseconds by default, and in Unit 10 you will see how to format dates and times however you like.

### 9.9 Safe number input

```python
def get_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("That is not a whole number, try again")

a = get_number("First number: ")
b = get_number("Second number: ")
print(f"Sum: {a + b}")
```

Putting `return int(text)` inside the `try` block means valid input exits the loop and returns immediately, while invalid input (like `"hello"`, an empty line, or `"5.5"`) jumps to `except ValueError:`, prints the message, and loops around to ask again.

### 9.10 Safe division

With `try`/`except`:

```python
a = int(input("First: "))
b = int(input("Second: "))

try:
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")
```

Checking first with `if`:

```python
a = int(input("First: "))
b = int(input("Second: "))

if b == 0:
    print("Cannot divide by zero")
else:
    print(a / b)
```

Both versions are completely valid here. Checking `if b == 0:` is very direct for a single division, while `try`/`except` scales better to situations where checking beforehand is awkward or impossible (such as opening a file that might disappear between the check and the open).

### 9.11 Save and load a dictionary

Saving script:

```python
import json

scores = {}

for i in range(5):
    name = input(f"Name {i + 1}: ").strip()
    score = int(input(f"Score {i + 1}: "))
    scores[name] = score

with open("scores.json", "w") as file:
    json.dump(scores, file, indent=2)

print("Saved.")
```

Loading and sorting script:

```python
import json

with open("scores.json") as file:
    scores = json.load(file)

pairs = []
for name, score in scores.items():
    pairs.append([score, name])

pairs.sort(reverse=True)

for score, name in pairs:
    print(f"{name}: {score}")
```

Running the second script in a fresh terminal confirms that the dictionary was genuinely saved to `scores.json` and reconstructed with integer scores intact. If `json.load()` ever raises `JSONDecodeError`, check whether `scores.json` is empty or incomplete.

### 9.12 Biggest number in a file

```python
numbers = []

with open("numbers.txt") as file:
    for line in file:
        line = line.strip()
        if line:
            numbers.append(int(line))

if numbers:
    print(f"Biggest: {max(numbers)}")
    print(f"Smallest: {min(numbers)}")
else:
    print("The file has no numbers in it")
```

The `if line:` guard skips blank lines so `int("")` does not raise a `ValueError`, and `if numbers:` protects `max()` and `min()` from crashing with a `ValueError` on an empty file.

### 9.13 Word count from a file

```python
counts = {}

with open("sample.txt") as file:
    for line in file:
        for word in line.split():
            word = word.strip(".,!?").lower()
            if word:
                counts[word] = counts.get(word, 0) + 1

pairs = []
for word, count in counts.items():
    pairs.append([count, word])

pairs.sort(reverse=True)

for count, word in pairs[:10]:
    print(f"{word}: {count}")
```

On [`sample.txt`](/code/09-files-and-errors/sample.txt), `"the"` and `"line"` tie at 4 occurrences each, followed by `"this"` and `"is"` at 2 each, and every remaining word at 1.

Both `.lower()` and `.strip(".,!?")` are necessary so `"The"` merges with `"the"` and `"with."` merges with `"with"`. Slicing `pairs[:10]` takes just the top ten entries.

### 9.14 Filter a file

```python
evens = []

with open("numbers.txt") as file:
    for line in file:
        line = line.strip()
        if line and int(line) % 2 == 0:
            evens.append(line)

with open("even_numbers.txt", "w") as file:
    for number in evens:
        file.write(number + "\n")

print(f"Found {len(evens)} even numbers")
```

Reading all the data into memory first and writing to a separate output file (`even_numbers.txt`) ensures you never accidentally wipe `numbers.txt` before reading it.

---

## Stretch

### 9.15 To-do list that remembers

```python
import json

def load_todos():
    try:
        with open("todos.json") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except ValueError:
        print("The save file is damaged, starting fresh")
        return []

def save_todos(todos):
    with open("todos.json", "w") as file:
        json.dump(todos, file, indent=2)

def get_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Please enter a number")

todos = load_todos()

while True:
    print()
    if todos:
        for i, todo in enumerate(todos, start=1):
            print(f"{i}. {todo}")
    else:
        print("(nothing to do)")

    print("\n1. Add 2. Remove 3. Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        todos.append(input("What? ").strip())
        save_todos(todos)
    elif choice == "2":
        index = get_number("Which number? ")
        if 1 <= index <= len(todos):
            print(f"Removed: {todos.pop(index - 1)}")
            save_todos(todos)
        else:
            print("No such item")
    elif choice == "3":
        break
```

For the "mark as done" extension, each item becomes a dictionary:

```python
todos = [
    {"text": "buy milk", "done": False},
]
```

And the display loop formats the checkbox:

```python
for i, todo in enumerate(todos, start=1):
    if todo["done"]:
        mark = "x"
    else:
        mark = " "
    print(f"{i}. [{mark}] {todo['text']}")
```

You can also write that `if`/`else` on one line as a conditional expression: `mark = "x" if todo["done"] else " "`. Remember to delete the old `todos.json` when switching from strings to dictionaries, or indexing `todo["done"]` on a string will raise a `TypeError`.

### 9.16 Grade book on disk

```python
import json

def load_grades():
    try:
        with open("grades.json") as file:
            return json.load(file)
    except (FileNotFoundError, ValueError):
        return {}

def save_grades(grades):
    with open("grades.json", "w") as file:
        json.dump(grades, file, indent=2)

grades = load_grades()

if grades:
    print(f"Loaded {len(grades)} students")
else:
    print("Starting with an empty grade book")

while True:
    name = input("Name (or 'done'): ").strip()
    if name.lower() == "done":
        break

    score = int(input("Score: "))
    grades[name] = score

save_grades(grades)

print("\nEveryone:")
for name in sorted(grades):
    print(f"{name}: {grades[name]}")
```

Catching `(FileNotFoundError, ValueError)` in one clause lets `load_grades()` start cleanly with an empty dictionary whether the file is missing or damaged.

### 9.17 A small CSV reader

```python
records = []

with open("data.csv") as file:
    header_line = file.readline().strip()
    columns = header_line.split(",")

    for line in file:
        line = line.strip()
        if not line:
            continue

        values = line.split(",")
        record = {}
        for i in range(len(columns)):
            record[columns[i]] = values[i]
        records.append(record)

for record in records:
    print(record)
```

Because an open file object remembers its current position, calling `file.readline()` advances past the header row so the subsequent `for line in file:` loop starts cleanly on line two.

Whether to convert `score` to an integer depends on what the reader is for: a general CSV reader cannot know which columns are numeric, so conversion usually happens for specific columns after reading. And if a row is missing a column, `values[i]` raises an `IndexError` unless you guard it (for example `values[i] if i < len(values) else ""`). Edge cases like missing columns and commas inside quoted fields are why real-world code uses Python's built-in `csv` module, which you will meet in Unit 10.

### 9.18 A calculator that does not crash

```python
def calculate(text):
    parts = text.split()

    if len(parts) != 3:
        return "Please write it as: number operator number"

    left_text, operator, right_text = parts

    try:
        left = float(left_text)
        right = float(right_text)
    except ValueError:
        return "Those were not numbers"

    if operator == "+":
        return left + right
    elif operator == "-":
        return left - right
    elif operator == "*":
        return left * right
    elif operator == "/":
        try:
            return left / right
        except ZeroDivisionError:
            return "Cannot divide by zero"
    else:
        return f"I do not know the operator {operator}"

while True:
    text = input("Calculate (or 'quit'): ").strip()
    if text.lower() == "quit":
        break
    print(calculate(text))
```

Checking `len(parts) != 3` up front handles inputs like `"7 *"` or `"hello"` cleanly before unpacking. Using `float()` rather than `int()` allows decimal numbers as well as integers.

Wrapping too much code in a single `try` block risks catching an unrelated exception and blaming the wrong thing. If the whole function sat inside `try ... except ValueError:`, a bug elsewhere in the function would be misreported as `"Those were not numbers"`. Keeping each `try` tightly wrapped around only the operation that can fail makes errors clear and honest.

As a design note, returning error strings from a function that normally returns numbers can make life awkward for callers that want to use the result in further math. A cleaner alternative for larger programs is to `raise ValueError("...")` inside `calculate()` (as in Unit 05) and let the main loop catch and print the error message.

### 9.19 File statistics

```python
filename = input("Filename: ").strip()

try:
    with open(filename) as file:
        text = file.read()
except FileNotFoundError:
    print(f"There is no file called {filename}")
else:
    lines = text.splitlines()
    words = text.split()

    print(f"Lines: {len(lines)}")
    print(f"Words: {len(words)}")
    print(f"Characters: {len(text)}")

    if not words:
        print("The file is empty, so there is nothing else to report")
    else:
        longest = words[0]
        for word in words:
            if len(word) > len(longest):
                longest = word
        print(f"Longest word: {longest}")

        counts = {}
        for word in words:
            word = word.strip(".,!?").lower()
            if word:
                counts[word] = counts.get(word, 0) + 1

        top = None
        for word, count in counts.items():
            if top is None or count > top[1]:
                top = [word, count]

        if top is None:
            print("There are no words to count, only punctuation")
        else:
            print(f"Most common: {top[0]} ({top[1]} times)")
```

Putting the analysis inside `else:` keeps it cleanly separated from the `try` block and skips it whenever the file cannot be opened. Checking `if not words:` protects `words[0]` from an `IndexError` on an empty file, and checking `if top is None:` protects against the sneaky second edge case where a file contains only punctuation like `"..."`, leaving `counts` empty after stripping.

---
title: Unit 09 - Files and errors
sidebar:
  label: Lesson
  order: 1
---

Example files for this unit: [`file_read.py`](/code/09-files-and-errors/file_read.py), [`file_write.py`](/code/09-files-and-errors/file_write.py), [`errors.py`](/code/09-files-and-errors/errors.py), [`validation.py`](/code/09-files-and-errors/validation.py), and [`save_data.py`](/code/09-files-and-errors/save_data.py), along with the sample data files [`sample.txt`](/code/09-files-and-errors/sample.txt) and [`scores.txt`](/code/09-files-and-errors/scores.txt). You can open them for reference, though every code snippet you need is also right here on this page.

Prerequisites: Unit 08 (dictionaries, `.items()`, and the counting pattern) and Unit 05 (`try` and `except`).

Every program you have written so far loses all of its data the moment it finishes running. If you close the terminal and start again, everything you typed is gone. Reading and writing files lets your programs save data on disk between runs, and combining files with the exception handling you learned in Unit 05 keeps your programs from crashing when a file is missing or malformed.

## 1. Reading a file

Take a quick look at [`sample.txt`](/code/09-files-and-errors/sample.txt) and [`file_read.py`](/code/09-files-and-errors/file_read.py). The standard way to open and read a file in Python is with a `with` statement.

```python
with open("sample.txt", "r") as file:
    contents = file.read()

print(contents)
```

Here is what each piece does:

- `open("sample.txt", "r")` opens the file for reading. `"r"` is the mode and is also the default, so `open("sample.txt")` means the same thing, though writing `"r"` explicitly can make your intent clearer.
- `as file` binds the open file object to the variable `file` inside the indented block.
- When execution leaves the `with` block, Python automatically closes the file, even if an error happens halfway through.

You might occasionally see older code written without `with`:

```python
file = open("sample.txt")
contents = file.read()
file.close()
```

That works, but it is easy to forget `file.close()` or skip it when an exception occurs. Always prefer `with`.

### The file path problem

The most frequent error when starting out with files is not a bug in your code at all; it is the file not sitting where Python expects it.

```
FileNotFoundError: [Errno 2] No such file or directory: 'sample.txt'
```

Python looks for `"sample.txt"` in your current working directory (the folder your terminal is currently in). When you see `FileNotFoundError`, check the exact filename in the error message, verify which folder your terminal is in, and either move the file there, switch folders, or pass the full path.

### Three ways to read a file

Python gives you three common ways to read text from an open file:

```python
# Everything at once, as a single string
with open("sample.txt") as file:
    contents = file.read()
print(contents)
```

```python
# All lines at once, as a list of strings
with open("sample.txt") as file:
    lines = file.readlines()
print(lines)
```

```python
# One line at a time, in a loop
with open("sample.txt") as file:
    for line in file:
        print(line)
```

Iterating line by line with `for line in file:` is the best default for almost everything. It is readable and handles huge files without loading the whole thing into memory at once.

### The newline problem

If you run that `for line in file:` snippet, you will notice a blank line printed between every line of text. Each line read from a file still includes the trailing newline character `"\n"` at the end, and `print()` adds a second newline of its own.

There are two common ways to fix that:

```python
for line in file:
    print(line.strip())
```

```python
for line in file:
    print(line, end="")
```

Using `line.strip()` removes whitespace and newlines from both ends of the line, which is usually what you want when parsing data. If your file has meaningful leading indentation that you want to preserve, use `line.rstrip("\n")` instead to remove only the trailing newline.

### Reading structured lines into a dictionary

Suppose you have [`scores.txt`](/code/09-files-and-errors/scores.txt), where each line has the form `name,score`. You can parse it straight into a dictionary:

```python
scores = {}

with open("scores.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        name, score = line.split(",")
        scores[name] = int(score)

print(scores)
```

Notice the steps in order: strip the newline, skip any blank lines (which are common at the end of text files), split on the comma, unpack into `name` and `score`, and convert `score` with `int()`. Just like `input()`, everything read from a text file comes in as a string, so numeric conversions are up to you.

## 2. Writing and appending to files

Open [`file_write.py`](/code/09-files-and-errors/file_write.py) to follow along. To write to a file, open it with mode `"w"`.

```python
with open("output.txt", "w") as file:
    file.write("Hello\n")
    file.write("Second line\n")
```

Keep three things in mind when writing files:

1. Opening a file in `"w"` mode immediately wipes its existing contents if the file already exists (and creates the file if it does not). Running the code above twice still leaves only two lines in `output.txt`, not four.
2. Unlike `print()`, `file.write()` does not add a newline automatically, so you must include `"\n"` yourself whenever you want a line break.
3. `file.write()` only accepts strings. Calling `file.write(42)` raises a `TypeError`; convert numbers with `str(42)` or an f-string first.

```python
with open("output.txt", "w") as file:
    file.write(str(42) + "\n")
```

### Appending with `"a"`

If you want to add new lines to the end of a file without erasing what is already there, open it in append mode `"a"`.

```python
with open("log.txt", "a") as file:
    file.write("Something happened\n")
```

Running this three times adds three lines to `log.txt`. In short, `"w"` replaces the file and `"a"` adds to the end of it.

A classic bug when writing files is putting `open(..., "w")` inside a loop:

```python
# Wrong: opens and wipes the file on every iteration
for i in range(1, 6):
    with open("numbers.txt", "w") as file:
        file.write(f"{i}\n")
```

Because `"w"` empties the file every time it opens, `numbers.txt` ends up holding only `5`. Open the file once outside the loop instead:

```python
with open("numbers.txt", "w") as file:
    for i in range(1, 6):
        file.write(f"{i}\n")
```

### Summary of file modes

```
"r"   read     opens an existing file for reading (raises FileNotFoundError if missing)
"w"   write    creates the file or wipes it if it already exists
"a"   append   creates the file or adds to the end if it already exists
```

## 3. Handling file errors

Open [`errors.py`](/code/09-files-and-errors/errors.py). You already learned `try`, `except`, `else`, `finally`, and `raise` in Unit 05:

```python
try:
    number = int(input("Number: "))
except ValueError:
    print("That was not a number")
```

With files, `try` and `except` become essential, because files live outside your program. A file might be missing, moved, or hand-edited into a broken format.

```python
try:
    with open("missing.txt") as file:
        contents = file.read()
except FileNotFoundError:
    print("There is no file called missing.txt")
```

Trying to open the file and catching `FileNotFoundError` is the standard Python approach. Reading structured data from a file can also fail in more than one way, so you can attach separate `except` blocks for each expected failure. Here is an example reading [`scores.txt`](/code/09-files-and-errors/scores.txt):

```python
total = 0
try:
    with open("scores.txt") as file:
        for line in file:
            name, score = line.strip().split(",")
            total += int(score)
except FileNotFoundError:
    print("There is no scores.txt next to this program")
except ValueError:
    print("A line in scores.txt is not in the form name,score")
else:
    print(f"Total: {total}")
```

Both a missing comma (failing to unpack into two variables) and a non-numeric score (failing `int(score)`) raise `ValueError`, while a missing file raises `FileNotFoundError`. If one shared message is enough, you can catch both in a single clause using a tuple: `except (FileNotFoundError, ValueError):`.

Notice how `print(f"Total: {total}")` sits inside the `else` block so that it only runs when reading succeeded, without expanding the `try` block. Just as in Unit 05, keep your `try` blocks as small as possible and catch only the specific exception types you expect; wrapping your whole program in a bare `except:` will hide real bugs. You also rarely need `finally` for file cleanup because the `with` statement closes the file automatically.

### Validation loops inside functions

Open [`validation.py`](/code/09-files-and-errors/validation.py). Now that you know functions from Unit 07, you can turn the Unit 05 validation loop into a clean reusable helper:

```python
def get_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("That is not a whole number, try again")

age = get_number("Your age: ")
print(f"Next year you will be {age + 1}")
```

Notice that `return int(text)` replaces `break`. As soon as the user types a valid integer, `return` exits both the loop and the function immediately; if `int(text)` raises `ValueError`, the `except` block prints the message and the loop asks again.

## 4. Saving structured data with JSON

Open [`save_data.py`](/code/09-files-and-errors/save_data.py). Converting dictionaries and lists to text and parsing them back by hand gets tedious fast. Python's built-in `json` module handles that for you.

```python
import json

scores = {"Ada": 88, "Grace": 95}

with open("scores.json", "w") as file:
    json.dump(scores, file)

with open("scores.json") as file:
    loaded = json.load(file)

print(loaded)                # {'Ada': 88, 'Grace': 95}
print(type(loaded))          # <class 'dict'>
```

`json.dump(data, file)` writes a Python list, dictionary, string, number, boolean, or `None` to an open file in JSON format, and `json.load(file)` reads it back with all of those types intact. Unlike plain text files, integers come back as integers rather than strings, and the saved file is still human-readable if you open it in a text editor.

For nested structures like a list of dictionaries, passing `indent=2` formats the file nicely across multiple lines instead of cramming everything onto one line:

```python
students = [
    {"name": "Ada", "score": 88},
    {"name": "Grace", "score": 95},
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=2)
```

One detail to know: if `json.load()` tries to read an empty or corrupted file, it raises `json.JSONDecodeError`. Because `JSONDecodeError` is a subclass of `ValueError`, an `except ValueError:` block catches it too.

## 5. Putting it together

Here is a persistent to-do list that brings together lists, loops, functions, JSON files, and exception handling.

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

    print("\n1. Add  2. Remove  3. Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        todos.append(input("What? ").strip())
        save_todos(todos)

    elif choice == "2":
        index = get_number("Which number? ")
        if 1 <= index <= len(todos):
            removed = todos.pop(index - 1)
            print(f"Removed: {removed}")
            save_todos(todos)
        else:
            print("No such item")

    elif choice == "3":
        break
```

Notice `enumerate(todos, start=1)`, which yields `(number, item)` pairs starting from `1` so you do not have to maintain a separate counter variable by hand.

`load_todos()` handles both the normal first run (when `todos.json` does not exist yet) and a corrupted save file without crashing, while `save_todos()` saves after every change so nothing is lost when you quit. Run the program, add a couple of items, quit, and run it again to see your items waiting for you.

If you want to push it further, try storing each item as a dictionary so you can mark items as done, adding a "clear all" option, or recording the date each item was added. In Unit 10, you will explore Python's standard library and learn how to organize your own code across modules.

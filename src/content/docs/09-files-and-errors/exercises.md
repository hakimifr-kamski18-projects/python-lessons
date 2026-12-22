---
title: Unit 09 Exercises
sidebar:
  label: Exercises
  order: 2
---

Predict the output of each snippet before you run it, and check back with the [Lesson](/09-files-and-errors/lesson/) whenever you need a refresher. Keep in mind that everything read from a file is text until you convert it, and always check that a file is in the folder you expect before blaming your code.

---

## Warm-ups

### 9.1 Predict the output

```python
with open("test.txt", "w") as file:
    file.write("one\n")

with open("test.txt", "w") as file:
    file.write("two\n")
```

What is inside `test.txt` after this runs?

### 9.2 Predict the output

```python
with open("test.txt", "w") as file:
    file.write("one\n")

with open("test.txt", "a") as file:
    file.write("two\n")
```

What is inside `test.txt` now, and how does this differ from 9.1?

### 9.3 What error?

Name the exception each snippet raises:

```python
with open("does_not_exist.txt") as file:
    print(file.read())
```

```python
with open("test.txt", "w") as file:
    file.write(42)
```

```python
text = "hello"
number = int(text)
```

```python
number = int("0")
print(100 / number)
```

### 9.4 Predict the output

```python
try:
    number = int("hello")
    print("A")
except ValueError:
    print("B")
print("C")
```

### 9.5 Predict the output

```python
try:
    number = int("5")
    print("A")
except ValueError:
    print("B")
print("C")
```

---

## Core

### 9.6 Count things in a file

Write a program that reports how many lines, words, and characters are in [`sample.txt`](/code/09-files-and-errors/sample.txt), and verify the answers by hand.

Make sure `sample.txt` is saved in the same folder as your script so your program can find it. Because different ways of splitting text can produce slightly different line counts (for instance `text.splitlines()` vs `text.split("\n")`), add a short comment in your code explaining which method you used and why.

### 9.7 Write a file

Ask the user for five favourite things and write them to a file, one per line. Then read the file back and print the items numbered from 1:

```
1. coffee
2. rain
...
```

Think about what happens if you run the program twice. Decide whether a second run should replace the old list or add to it, and make sure your file mode matches that decision.

### 9.8 A log file

Write a program that appends a line to `log.txt` every time it runs, recording the current date and time along with a message typed by the user.

To get the current timestamp (a preview of Unit 10), use:

```python
import datetime
now = datetime.datetime.now()
```

Converting `now` to a string (with `str(now)` or inside an f-string) gives a readable date and time. Run the program a few times and inspect `log.txt` to see the entries accumulate.

### 9.9 Safe number input

Take the validation loop you wrote in Unit 05 (`while True`, `try`, and `break`) and wrap it in a function `get_number(prompt)` that keeps asking until the user enters a valid whole number. Inside the function, `return int(text)` inside the `try` block replaces `break`, exiting both the loop and the function as soon as the input is valid.

Use `get_number()` to ask for two numbers and print their sum.

### 9.10 Safe division

Ask the user for two numbers and print the first divided by the second. First, handle division by zero using `try` and `except ZeroDivisionError`. Then write a second version without `try` that checks whether the divisor is zero beforehand.

Compare the two versions and note which one you prefer and why.

### 9.11 Save and load a dictionary

Ask the user for five names and scores, store them in a dictionary, and save it to disk with `json.dump()`. (If the user enters the same name twice, the newer score simply overwrites the earlier one.)

Then write a second script that loads the JSON file and prints the names and scores sorted from highest score to lowest. Run the second script in a fresh terminal to confirm the data really persisted on disk.

### 9.12 Biggest number in a file

Create a text file containing several numbers, one per line. Write a program that reads the file and prints the largest and smallest numbers. Remember to convert each line from text to an integer and skip any blank lines.

### 9.13 Word count from a file

Read a text file and count how many times each word appears using the dictionary counting pattern from Unit 08, then print the ten most common words.

Ignore case so `The` and `the` count together, and strip punctuation from the ends of words with `word.strip(".,!?")`. Words tied on count can appear in any order. Test your program on [`sample.txt`](/code/09-files-and-errors/sample.txt).

### 9.14 Filter a file

Read a file of numbers (one per line) and write a new file containing only the even numbers.

Double-check the filename in your `"w"` call before running your script so you do not accidentally wipe your input file.

---

## Stretch

### 9.15 To-do list that remembers

Write a to-do list program that persists its items between runs:

- Display the items numbered from 1, or `(nothing to do)` if the list is empty.
- Show a menu with Add, Remove, and Quit, looping until the user quits.
- Write `load_todos()` to read `todos.json` and return the list, returning an empty list if the file does not exist yet.
- Write `save_todos(todos)` and call it after every change.

Once that works, extend it so users can mark items as done by storing each item as a dictionary instead of a plain string:

```python
[{"text": "buy milk", "done": False}]
```

Delete your old `todos.json` after changing the data shape, since the old file holds plain strings rather than dictionaries.

### 9.16 Grade book on disk

Ask for student names and scores, store them in a dictionary, and save it to JSON.

Then update the program so that if the JSON file already exists when it starts, it loads the saved students and lets the user add more entries or update existing scores rather than starting empty.

### 9.17 A small CSV reader

A CSV file stores comma-separated values with one record per line and a header row naming the columns:

```
name,score,subject
Ada,88,maths
Grace,95,english
```

Write a program that reads a CSV file like this and prints each record as a dictionary:

```python
{"name": "Ada", "score": "88", "subject": "maths"}
```

Hint: call `file.readline()` once to read the header line, and then loop over `file` to read the remaining rows starting from line two.

Afterward, think about two design questions: should `score` be converted to an integer here, and what happens if a row is missing a column?

### 9.18 A calculator that does not crash

Ask the user for an expression of the form `number operator number`, such as `7 * 3`, supporting `+`, `-`, `*`, and `/`.

Handle all of these gracefully without crashing:

- Non-numeric operands
- An unknown operator
- Division by zero
- Malformed input like `7 *` or `hello`

Keep your `try` blocks tightly focused on the lines that can raise the specific exceptions you catch. Then explain the danger of wrapping too much code inside a single `try` block.

### 9.19 File statistics

Ask the user for a filename and report the number of lines, words, and characters, along with the longest word and the most common word.

Handle both a missing file and an empty file cleanly without crashing. An empty file (or a file containing only punctuation) is an easy edge case to overlook when searching for the longest or most common word.

---

## Check yourself

Try to do these without looking back at your notes.

- Open and read a file line by line using `with`.
- Write to a file and explain the difference between `"w"` and `"a"`.
- Explain why iterating over a file's lines produces extra blank lines if you print them raw.
- Write a `try` and `except` block that handles a missing file.
- Save a dictionary with `json.dump()` and load it back with `json.load()`.

---
title: Unit 00 solutions
sidebar:
  label: Solutions
  order: 3
---

## 1. Get a program to run

There is no single "correct" output here. The goal is simply to confirm that the full cycle works: you edit a `.py` file, click Run, and see your output.

Where the output appears depends on your editor, though most display it in a Terminal or Output panel at the bottom of the window. Clicking Run a second time runs the entire script again from the top and prints your message a second time, because Python starts fresh on every run.

If clicking Run did nothing, fix that editor setup issue before moving on to Unit 01.

## 2. Use the Python console as a calculator

```text
12 + 30  ->  42
100 - 45 ->  55
7 * 8    ->  56
10 / 4   ->  2.5
2 ** 10  ->  1024
```

- `10 / 4` evaluates to `2.5` rather than `2`. In Python 3, regular division (`/`) always produces a decimal number, even when the division is exact (for example, `10 / 2` gives `5.0`). You will see both division operators in Unit 01.
- `**` is the exponentiation operator ("to the power of"), so `2 ** 10` is 2 raised to the 10th power, which is `1024`. Python uses `**` because `^` is reserved for a different operation.

## 3. Write your first multi-line file

Any valid three-line program works here:

```python
print("My name is Ada")
print("I am learning Python")
print("My favourite food is noodles")
```

The main thing to check is that your file name actually ends in `.py`. An editor will happily let you save a file called `about_me` with no extension, and then Run may not know it is Python.

## 4. Break it on purpose

Compare what you predicted with what Python actually reported. Your Python version may place the `^` caret slightly differently, so focus on the last line of each message.

**Deleting the closing `)`**

```text
  File "about_me.py", line 2
    print("I am learning Python"
         ^
SyntaxError: '(' was never closed
```

Notice that the caret points to the opening `(` rather than the end of the line. Python is showing you which opening parenthesis never got matched with a closing one.

**Deleting the closing `"`**

```text
  File "about_me.py", line 2
    print("I am learning Python)
          ^
SyntaxError: unterminated string literal (detected at line 2)
```

An "unterminated string literal" is a piece of text in quotes that never ends. Once Python sees the opening `"`, it treats everything after it as text until it hits the end of the line without finding a closing `"`.

**Removing both parentheses (`print "hello"`)**

```text
    print "hello"
    ^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
```

Python recognises that you tried to use the older Python 2 style of `print` without parentheses and helpfully reminds you that Python 3 requires `print(...)`.

**Capitalising the `P` (`Print("hello")`)**

```text
Traceback (most recent call last):
  File "about_me.py", line 2, in <module>
    Print("hello")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

Notice that this is a `NameError` (a runtime error) rather than a `SyntaxError`. The syntax is valid Python, so the program starts running and prints line 1, then stops on line 2 because Python is case-sensitive and treats `Print` and `print` as completely different names. Whenever you see a `NameError`, check the spelling and capitalisation character by character.

## 5. Read an error without panicking

Running `broken.py` produces output like this (your file path will reflect where you saved it):

```text
  File "broken.py", line 10
    print("Line two)
          ^
SyntaxError: unterminated string literal (detected at line 10)
```

1. **Last line:** `SyntaxError: unterminated string literal (detected at line 10)`
2. **File and line:** `broken.py`, line 10 (if you left the blank lines intact; if you edited the file, your line number may differ).
3. **What is missing:** The closing double quote `"` after `Line two`.
4. **Why `"Line one"` never printed:** Because `SyntaxError` means Python could not parse the file before starting execution, so none of the code ran at all, not even the valid lines above the mistake. By contrast, a runtime error like `NameError` or `TypeError` happens after the program has already started running.

Once you change line 10 to `print("Line two")`, all three lines print normally.

## 6. The comment test

With the `#` in place, Python ignores the line:

```python
# I like noodles because they are quick
```

Once you remove the `#`, Python tries to run `I like noodles because they are quick` as code and stops with `SyntaxError: invalid syntax`. Because it is a syntax error, none of the `print()` lines above it run either.

If your comment happened to be a single word (such as `# noodles`), removing the `#` produces a `NameError` instead, because a single word is valid Python syntax for a variable name, just one that has not been defined. In that case, the `print()` lines above it *do* run before the error occurs.

## 7. From scratch, with no notes

```python
print("First line")
print("Second line")
print("Third line")
```

The exact words do not matter. What counts is being able to create and run a working `.py` file from a blank page.

## Stretch

Here is an example of drawing a small house with `print()`:

```python
print("   /\\")
print("  /  \\")
print(" /____\\")
print(" |    |")
print(" |____|")
```

You need two backslashes (`\\`) to print a single `\`. A single backslash starts an **escape sequence**, which is a backslash paired with another character to represent something special (for example, `\n` represents a new line). Writing `\\` tells Python you want a literal backslash character.

There are two clean ways to print double quotes inside a string:

```python
# Option 1: wrap the string in single quotes
print('She said "hello"')

# Option 2: escape the inner double quotes with a backslash
print("She said \"hello\"")
```

Option 1 is quick and readable whenever your text only contains double quotes. Option 2 works in any situation, even if your string needs to contain both single and double quotes, because `\"` tells Python to treat the quote as a normal character rather than the end of the string.

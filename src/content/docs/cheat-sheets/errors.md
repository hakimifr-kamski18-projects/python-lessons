---
title: Errors, and what to do about them
---

When Python prints an error message, read it from the bottom up, out loud. The last line names the error type and explains what went wrong. Right above it is the line of code that failed, and above that is a `File` line giving the filename and line number. If there are several `File` lines, start with the one closest to the bottom.

Here is an example of a runtime error, meaning an exception that happened while the program was running.

```
Traceback (most recent call last):
  File "example.py", line 5, in <module>
    print(total + "5")
          ~~~~~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

The bottom line tells you it is a `TypeError` caused by adding an `int` and a `str`. Directly above that is the failing line of code, with `~` and `^` markers highlighting the exact expression that failed, and above that is `File "example.py", line 5`. You can ignore the `Traceback (most recent call last):` header at the top.

## SyntaxError

A `SyntaxError` means the file is not valid Python, so none of it runs, not even the lines above the mistake.

```
  File "example.py", line 3
    if x > 5
            ^
SyntaxError: expected ':'
```

In a `SyntaxError`, Python shows the offending line with a `^` caret underneath it pointing to where it stopped understanding your code. That spot is sometimes a line after the real typo (for instance, if you forgot to close a parenthesis on the line before), so read the message carefully and look just before the caret too.

The most frequent causes are:

- A missing `:` at the end of an `if`, `elif`, `else`, `for`, `while`, `def`, or `class` line.
- An opening bracket, parenthesis, or quote that was never closed.
- A curly quote such as `“` or `”` copied from a chat app or word processor instead of a straight `"`. Python reports this as `invalid character '“' (U+201C)`.
- Writing `print "hello"` without parentheses, which is outdated Python 2 syntax that still appears in old tutorials.

Because Python stops at the first syntax error it finds, fix one, run the file again, and see if any others remain.

## IndentationError

```
IndentationError: expected an indented block after 'if' statement on line 2
IndentationError: unexpected indent
```

Python uses indentation to define code blocks, so this error means the spacing at the start of a line does not match the structure of your code. `expected an indented block` means the line after a colon needs to be indented, while `unexpected indent` means a line was indented when it should not have been.

Use four spaces for each level of indentation. If you see a `TabError` instead, your file mixes tabs and spaces, which usually happens when a file is edited in two different editors with different settings.

## NameError

```
NameError: name 'totle' is not defined
```

A `NameError` means you used a variable or function name that Python does not recognise at that point in the program. Work through these four checks in order:

1. Check for a typo by comparing the definition and the use letter by letter.
2. Check capitalisation, since `Print` and `print` are completely different names in Python.
3. Check whether the variable was assigned before the line that reads it.
4. Check scope, because a variable created inside a function is local and cannot be accessed outside it.

## UnboundLocalError

```
UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
```

This happens inside a function when you try to read a local variable before giving it a value. It can also surprise you if you assign to a name later in the same function, because any assignment inside a function makes Python treat that name as local for the entire function, even on lines above the assignment.

To fix it, initialise the variable before reading it, or pass the value into the function as a parameter.

## TypeError

```
TypeError: can only concatenate str (not "int") to str
TypeError: unsupported operand type(s) for +: 'int' and 'str'
TypeError: 'NoneType' object is not subscriptable
TypeError: 'int' object is not iterable
TypeError: greet() takes 1 positional argument but 2 were given
TypeError: greet() missing 1 required positional argument: 'name'
```

A `TypeError` means the operation itself is valid Python, but you gave it the wrong type of value.

- `"5" + 5` fails because you cannot add a string and an integer. Convert one side with `int()` or `str()`.
- `len(5)` fails because `len()` only works on objects that have a length, like strings, lists, or dictionaries.
- `something[0]` where `something` is `None` usually means a function forgot its `return` statement and returned `None` instead of a list or string.
- `for n in 5:` fails because an integer is not iterable. If you want to loop five times, you probably meant `range(5)`.
- `takes 1 positional argument but 2 were given` or `missing 1 required positional argument` means the number of arguments in your function call does not match the number of parameters in the `def` line.

Whenever you hit a `TypeError`, start by printing the types of the values involved:

```python
print(type(a), type(b))
```

More often than not, one of them is a string when you expected a number, because both `input()` and reading from files always return strings.

## ValueError

```
ValueError: invalid literal for int() with base 10: 'hello'
ValueError: could not convert string to float: '1,5'
ValueError: list.remove(x): x not in list
```

A `ValueError` means the value has the right type, such as a string, but its content is invalid for what you asked Python to do. For example, `int("hello")` fails because `"hello"` is a string, yet it does not contain digits that can become an integer.

Common situations that raise a `ValueError` include:

- A user typing text when your program expected a number.
- Calling `int("1.75")`, because `int()` will not silently drop a decimal point (use `float()` instead).
- Converting an empty string, often caused by a blank line at the end of a file.
- Calling `items.remove(x)` or `items.index(x)` when `x` is not in the list. Checking `x in items` first avoids the exception.

When bad input comes from a user rather than a bug in your code, handle `ValueError` with `try` and `except`, as covered in Unit 05.

## KeyError

```
KeyError: 'colour'
```

A `KeyError` means you tried to look up a key that does not exist in a dictionary. Because the message prints the exact missing key, check its spelling and make sure it was actually added to the dictionary. If a key might legitimately be missing, use `scores.get("colour", default_value)` instead of square brackets.

## IndexError

```
IndexError: list index out of range
```

An `IndexError` means you asked for an index that does not exist in a list, string, or tuple. Because indices start at `0`, the last valid index is `len(items) - 1` (or `-1`), so `items[len(items)]` is always one step past the end.

This error also appears if you remove items from a list inside a `for i in range(len(items)):` loop, because the list shrinks while `i` keeps counting up. Note that removing items inside a plain `for item in items:` loop does not raise an `IndexError`, which is actually worse because it silently skips items as positions shift. Never add or remove items from a list while iterating over it.

## AttributeError

```
AttributeError: 'str' object has no attribute 'append'
AttributeError: 'NoneType' object has no attribute 'lower'
```

An `AttributeError` means you asked a value for a method or attribute it does not have. The first example happens when you call a list method on a string, while the second almost always means a variable holds `None` because a function forgot to return a value.

Print both the value and its type, and double-check the spelling of the method name. If the error involves an instance of your own class, see the next section.

## Errors with classes

These errors come up from Unit 11 onwards, and almost all of them trace back to a missing `self`, a missing `self.` prefix, or missing parentheses.

```
TypeError: Dog.bark() takes 0 positional arguments but 1 was given
```

You left `self` out of the method's `def` line. Calling `rex.bark()` automatically passes `rex` as the first argument, so every method needs `self` as its first parameter even if it takes no other arguments. Write `def bark(self):`.

```
TypeError: Dog.__init__() missing 1 required positional argument: 'name'
```

You instantiated the class without passing all the arguments `__init__` requires. Count the parameters after `self` in `__init__` and pass that many values when creating the instance, such as `Dog("Rex")`.

```
TypeError: Dog() takes no arguments
```

Python did not find an `__init__` method on the class, usually because the name was misspelt. Make sure there are two underscores on each side and that you did not accidentally write `__int__`.

```
AttributeError: 'Dog' object has no attribute 'nmae'
AttributeError: 'Dog' object has no attribute 'name'
```

The instance does not have an attribute with that name. If it is a typo like `nmae`, compare it with the `self.name = ...` line in `__init__`. If the spelling looks fine, check that `__init__` actually assigns `self.name = name` rather than `name = name`. Without `self.`, the value is stored in a local variable that disappears as soon as `__init__` finishes, so the error only surfaces later when another method tries to read `self.name`.

```
NameError: name 'name' is not defined. Did you mean: 'self.name'?
```

Inside a method you wrote `name` instead of `self.name`. Attributes belonging to an instance always need the `self.` prefix inside the class. Python often suggests the fix at the end of the message.

```
TypeError: Dog.bark() missing 1 required positional argument: 'self'
```

You called a method on the class itself instead of an instance, usually because you wrote `rex = Dog` without parentheses. That makes `rex` another name for the class rather than a new object. Write `rex = Dog("Rex")` instead.

There is also one common surprise that is not an error at all:

```
<bound method Dog.bark of <__main__.Dog object at 0xe33d5ee08d70>>
```

If you see output like this, you printed a method without calling it, such as `print(rex.bark)`. Without parentheses the method does not run, so Python prints a description of the method itself. Write `print(rex.bark())`. Similarly, seeing `<__main__.Dog object at 0x...>` means you printed an instance whose class does not define a `__str__` method.

## ModuleNotFoundError

```
ModuleNotFoundError: No module named 'randon'
```

Python could not locate the module you tried to import. Check the spelling first. If you are importing your own file, make sure it is in the same folder as the program you are running, that its filename ends in `.py`, and that you wrote the `import` statement without `.py`.

## FileNotFoundError

```
FileNotFoundError: [Errno 2] No such file or directory: 'data.txt'
```

This is almost never a bug in your Python logic. It simply means the file is not in the folder where Python is looking. Read the exact path shown in the error message, verify where the file actually lives on your machine, and either move the file into your working directory or pass the full path to `open()`.

## ZeroDivisionError

```
ZeroDivisionError: division by zero
```

Your code tried to divide by zero, usually because a variable turned out to be `0` unexpectedly. Print the divisor right before the division to see why it is zero. This happens very frequently when calculating an average over an empty list where the count is `0`.

## JSONDecodeError

```
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Python tried to parse data that is not valid JSON. In practice this is almost always an empty file, often left behind if a program stopped before finishing a write. Because `JSONDecodeError` is a subclass of `ValueError`, catching `ValueError` catches it too.

## EOFError

```
EOFError: EOF when reading a line
```

Your program called `input()`, but there was no input stream available to read from. This usually happens if you run an interactive script in an environment that does not accept keyboard input, or if input was redirected from a file that ran out of lines. Run the program in a normal terminal or using your editor's Run button where you can type responses.

## KeyboardInterrupt

```
KeyboardInterrupt
```

This is not a bug in your code. It simply means you manually stopped a running program using your editor's Stop button or `Ctrl+C`. If you had to stop it because the program seemed frozen, look for a `while` loop whose condition never becomes `False`.

## RecursionError

```
RecursionError: maximum recursion depth exceeded
```

A function called itself too many times without reaching a stopping condition. You will only run into this if you try the optional exercise 7.19. Check that your base case is reachable and that each recursive call moves closer to it.

## A step-by-step way to debug

1. Read the last line of the traceback out loud to get the error type and message.
2. Read the line of code above it, then the `File ... line N` line above that to find where it happened. If there are multiple `File` lines, start with the one closest to the bottom.
3. Open your file to that line and read the code carefully.
4. Put the error message into your own words so you are sure what Python is telling you.
5. Form a hypothesis and test it by printing a value, checking a type, or changing one thing at a time.
6. If the failing line looks completely fine, inspect the lines above it. A mistake earlier in the program often only shows up several lines later.

Two quick print calls solve a huge percentage of beginner bugs:

```python
print(repr(value))     # shows the exact value, including quotes and hidden spaces
print(type(value))     # confirms the value's actual type
```

## When you are stuck

Strategic `print()` calls can quickly show you what your program is actually doing instead of what you assume it is doing.

```python
print("value is", repr(value), "and its type is", type(value))   # inspect a value
print("A: before the loop")                                      # check which lines ran
print("B: inside the loop, i is", i)
```

If a loop runs hundreds or thousands of times, print only a handful of iterations so the output stays readable.

```python
for i in range(1000):
    if i < 5 or i > 995:
        print("i is", i)
```

When a larger program is broken and you cannot spot why, isolate the problem. Copy the code into a temporary file, delete lines that seem unrelated to the bug one at a time, and run it after each removal. Stop when deleting one more line makes the bug disappear. Whatever remains is the core of the problem, and spotting a mistake in four lines is much easier than hunting through forty.

Avoid running the exact same code over and over without changing anything, because it will keep doing the exact same thing. Change one thing at a time and predict what should happen before you click Run.

Finally, know when to step away. If you have been staring at the same bug for ten minutes with no fresh idea to try, take a short break or search online for the exact last line of the error message in quotes along with the word `python`. Once you understand the answer, close the tab and type the fix yourself. If frustration is starting to convince you that you are bad at programming, stop for the day. Almost every problem looks much smaller after a good night's sleep.

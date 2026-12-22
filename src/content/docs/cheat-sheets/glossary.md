---
title: Glossary
---

This page explains the programming terms used throughout the course in plain language. If you run into a term elsewhere that is not listed here, search for it online with the word `python` added to your query.

## Values and types

**value** is a piece of data that a program works with, such as `25`, `"hello"`, or `[1, 2]`.

**variable** is a name that refers to a value. Writing `age = 25` creates a variable called `age` and points it at `25`.

**type** is the category a value belongs to, such as integer, string, or list. You can check any value's type with `type(x)`.

**int** (short for integer) is a whole number with no decimal point, such as `25` or `-4`.

**float** (short for floating-point number) is a number with a decimal point, such as `1.75` or `3.0`.

**string** (`str`) is a sequence of characters wrapped in quotes, such as `"hello"`.

**boolean** (`bool`) is a value that is either `True` or `False`.

**None** is Python's special value representing the absence of a value. A function that finishes without a `return` statement returns `None`.

**literal** is a value written directly in your source code, such as `25` or `"hello"`. A variable name like `age` is not a literal.

**truthy and falsy** describe how a non-boolean value behaves when tested inside an `if` or `while` condition. Falsy values count as `False` and include `0`, `0.0`, `""`, `[]`, `{}`, and `None`. Almost everything else is truthy and counts as `True`.

**f-string** is a string prefixed with `f` that lets you embed expressions inside curly braces, such as `f"Hi {name}"`.

**concatenate** means to join two strings end to end with `+`, such as `"Ada" + " Lovelace"`. You will also see this word in Python's own `TypeError` messages.

**title case** is text where every word starts with a capital letter. Calling `"ada lovelace".title()` returns `"Ada Lovelace"`.

**newline** is the invisible character that marks the end of a line of text. Inside a string it is written as `\n`, and every line read from a file ends with one.

**escape character** is a backslash `\` followed by a character that represents something special inside a string, such as `\n` for a newline or `\t` for a tab.

**trailing** means appearing at the end. A trailing space is an invisible space at the end of a string, and a trailing comma is a comma after the last item in a tuple or list.

**repr** is a built-in function that shows a value the way it would be written in Python code, with quotes and escape characters visible. Calling `print(repr("hi "))` prints `'hi '`.

**case sensitive** means uppercase and lowercase letters are treated as different. Both variable names and string comparisons in Python are case sensitive.

**normalise** means converting text into a consistent standard form before comparing or storing it, such as calling `.strip().lower()` on user input.

## Collections and sequences

**list** is an ordered, mutable collection of items written in square brackets, such as `[1, 2, 3]`.

**dictionary** (`dict`) is a mutable collection of key-value pairs where you look up values by key, such as `{"Ada": 88}`.

**tuple** is an ordered, immutable collection of items written in parentheses, such as `(3, 4)`.

**unpacking** is assigning the items of a tuple, list, or other sequence into separate variables at once. Writing `x, y = point` unpacks a two-item tuple, and `for a, b in pairs:` unpacks each pair in a loop.

**key** is the unique identifier used to store and look up a value in a dictionary.

**index** is an integer position inside a sequence such as a list, string, or tuple. Indices start at `0`, so the first item is at index `0` and the last item is at index `-1`.

**slice** is a subsequence extracted from a list, string, or tuple using `[start:stop:step]`, such as `name[1:4]` or `items[::-1]`.

**sequence** is an ordered collection whose items can be accessed by index and iterated over. Strings, lists, and tuples are all sequences.

**swap** means exchanging the values of two variables. In Python you can do this in one line with `a, b = b, a`.

**nested** means placed inside another structure of the same kind, such as a list inside a list, a dictionary inside a dictionary, or a loop inside a loop.

**in place** means modifying an existing object directly rather than creating a new one. `items.sort()` sorts a list in place, while `sorted(items)` leaves the original untouched and returns a new list.

**alias** is a second variable referring to the exact same object in memory. Writing `b = a` on a list makes `b` an alias of `a`, so mutating one mutates both.

**pair** is a two-element group of related values, such as `("Ada", 88)`.

**parallel lists** are two or more lists where the items at the same index belong together, such as a list of names and a matching list of scores.

**hashable** describes an immutable value that Python can use as a dictionary key. Strings, numbers, and tuples of hashable items are hashable, while lists are not.

## State and iteration

**mutable** means a value can be modified after it is created. Lists and dictionaries are mutable.

**immutable** means a value cannot be modified after it is created. Strings, integers, floats, and tuples are immutable, so "changing" a string always produces a brand new string.

**assignment** is binding a variable name to a value with `=`. Assigning to an existing variable replaces what it previously pointed to.

**initialise** means giving a variable its starting value before using it. Initialising `total` to `0` means writing `total = 0` before a loop.

**iterate** means moving through the items of a collection or sequence one by one, usually with a `for` loop. Each single pass through the loop is an **iteration**, and any object you can loop over is called an **iterable**.

**increment** means adding 1 to a numeric variable, usually with `count += 1`.

**accumulator** is a variable that collects a running result across iterations of a loop, such as `total` when summing numbers or a list that you append to on each pass.

**pattern** is a reusable coding structure that shows up across many problems, such as the accumulator pattern or the dictionary counting pattern.

**trace** means stepping through a loop or function by hand on paper, recording each variable's value after every line or iteration.

**off-by-one** is a common bug where a loop runs one time too many or too few, or an index is shifted by one. Remembering that `range(5)` stops at `4` helps prevent these.

**edge case** is an unusual or boundary input, such as an empty list, an empty string, or zero, that can break code that works fine on ordinary inputs.

## Expressions and control flow

**operator** is a symbol or keyword that performs an operation on values, such as `+`, `-`, `==`, `and`, or `in`.

**operand** is a value that an operator works on. In `2 + 3`, both `2` and `3` are operands.

**expression** is any piece of code that evaluates to a value. Both `2 + 3` and `"hello"` are expressions.

**statement** is a complete instruction that Python executes, such as an assignment (`x = 5`), an `if` block, or a `return`.

**precedence** is the order in which Python evaluates operators when an expression has more than one. In `2 + 3 * 4`, multiplication has higher precedence than addition, so the result is `14`.

**condition** is an expression evaluated as `True` or `False` to decide whether an `if` branch or `while` loop should run.

**evaluate** means computing the resulting value of an expression. When we say Python evaluates the right side of `=` first, it finishes calculating that value before storing it in the variable on the left.

**branch** is one possible path through an `if` / `elif` / `else` structure. Only one branch runs.

**keyword** is a word reserved by Python's syntax, such as `if`, `for`, `def`, `class`, and `return`. Keywords cannot be used as variable names.

**side effect** is anything a function does besides returning a value, such as printing to the screen, writing to a file, or mutating a list passed into it.

## Functions

**function** is a named, reusable block of code defined with `def` that can take inputs and return a result.

**method** is a function that belongs to an object and is called using dot notation, such as `name.upper()`. Methods you define yourself live inside a `class` and take `self` as their first parameter.

**call** means executing a function or method by writing its name followed by parentheses, such as `greet("Ada")`.

**parameter** is the variable name listed in a function's `def` line that receives an input. In `def greet(name):`, `name` is the parameter.

**argument** is the actual value you pass into a function when you call it. In `greet("Ada")`, `"Ada"` is the argument.

**return value** is the value a function hands back to its caller using `return`. Unlike `print()`, which only displays text on screen, a return value can be stored in a variable or passed into another expression.

**default argument** is a fallback value specified in a function definition and used when the caller omits that argument, such as `greeting="Hello"` in `def greet(name, greeting="Hello"):`.

**keyword argument** is an argument passed by naming its parameter explicitly in the call, such as `greet(name="Ada")`.

**scope** is the region of a program where a variable name can be seen and used. Variables created inside a function are only in scope inside that function.

**local** describes a variable or parameter created inside a function. It exists only while that function is running and cannot be accessed from outside.

**global** describes a variable created at the top level of a file, outside any function or class, so it exists for the lifetime of the program.

**docstring** is a string literal placed as the first statement inside a function, class, or module to document what it does.

## Errors and exceptions

**bug** is a mistake in a program that causes it to crash or produce the wrong result.

**exception** is an error detected while a program is running, such as `ValueError` or `ZeroDivisionError`. Unit 05 covers how to handle them.

**try / except** is a Python construct for handling exceptions. Code that might fail goes inside `try`, and the matching `except` block defines how to recover if a specific exception type is raised.

**catch** means intercepting an exception with an `except` block so the program can handle it instead of crashing.

**bare except** is an `except:` clause with no exception type specified. Avoid it, because it silently catches everything, including typos and bugs in your own code.

**raise** means triggering an exception. Python raises exceptions automatically when something goes wrong, and you can raise them yourself with `raise ValueError("message")`.

**traceback** is the error report Python prints when an unhandled exception stops a program, starting with `Traceback (most recent call last)`. Read it from the bottom up.

**caret** is the `^` symbol that Python prints under a line of code in a `SyntaxError` or traceback to point at where the problem was detected.

**syntax** is the set of grammar rules that defines valid Python code. If a file has a syntax error, Python refuses to run any of it until the error is fixed.

**whitespace** refers to spaces, tabs, and blank lines. In Python, leading whitespace at the start of a line defines code structure.

**indentation** is the leading spaces at the start of a line that group statements into blocks under `if`, `for`, `while`, `def`, and `class`. Use four spaces per level.

## Organising code and problem solving

**module** is a Python file containing reusable functions, classes, or variables that you can load into another file with `import`. Both standard library tools like `random` and your own `.py` files are modules.

**import** is the statement that loads a module so your code can use what it defines.

**comment** is a note for human readers starting with `#`. Python ignores comments completely when running your code.

**prompt** is the message shown to the user when asking for input, such as `"Name? "` in `input("Name? ")`.

**editor** is the application where you write, save, and run your Python files.

**console** is the text panel or window where your program prints output and reads keyboard input. It is also called a terminal or shell.

**parse** means analysing raw text and converting it into structured data your program can work with, such as turning a line of CSV text or JSON into Python lists and dictionaries.

**type hint** is an optional annotation that notes what type a parameter or return value is expected to have, such as `def double(n: int) -> int:`. Python does not enforce type hints at runtime, and this course does not require them.

**refactor** means reorganising or cleaning up existing code to make it clearer without changing what it does.

**boilerplate** is standard, repetitive code that you include in many files with little change, such as the `if __name__ == "__main__":` guard.

**validation loop** is a loop (typically `while True` with `try` and `except`) that keeps prompting the user until they provide valid input. Unit 05 introduces this pattern.

**guard** is an early check at the start of a function or block that handles an invalid or edge case right away, such as checking `if not items:` before computing an average.

**algorithm** is a clear, step-by-step procedure for solving a problem.

**binary search** is an efficient search algorithm for sorted data that repeatedly cuts the remaining search range in half.

**recursion** is a technique where a function solves a problem by calling itself on a smaller version of the same problem until it reaches a stopping case.

**comprehension** is a compact syntax for building a list, dictionary, or set from an iterable in a single expression. It is not required in this course, though you will see it often in Python code.

**library** is a collection of pre-written modules you can use in your own programs. Python's standard library comes built in with Python itself.

**deprecated** describes a feature or function that still works for now but is considered outdated and may be removed in a future version.

## Classes and inheritance

**class** is a blueprint for creating your own custom type of value, defining its attributes and methods with the `class` keyword. Unit 11 covers classes in detail.

**object** is a value in Python that bundles data and behaviour together. Every value in Python is an object, which is why error messages say things like `'str' object`.

**instance** is a specific object created from a class. Running `account = BankAccount("Ada")` creates an instance of `BankAccount`.

**instantiate** means creating a new instance of a class by calling the class like a function, such as `BankAccount("Ada")`.

**attribute** is a variable attached to an object and accessed with a dot, such as `account.balance`.

**self** is the conventional name for the first parameter of every method in a class. It refers to the specific instance the method was called on, so attributes are accessed as `self.balance`.

**`__init__`** (often pronounced "dunder init") is the special method that Python runs automatically when you create a new instance of a class, used to set up its initial attributes.

**`__str__`** is the special method that returns the human-readable string `print()` displays for an instance of your class.

**inheritance** is defining a new class based on an existing one so the new class automatically receives its attributes and methods. Unit 12 covers inheritance.

**parent class** is the existing class that another class inherits from. In `class Dog(Animal):`, `Animal` is the parent class. Other resources also call this a base class or superclass.

**child class** is a new class that inherits from a parent class and can extend or customise its behaviour. In `class Dog(Animal):`, `Dog` is the child class, also called a subclass.

**override** means defining a method in a child class with the same name as one in the parent class so the child's version runs instead.

**super()** gives a child class access to methods on its parent class, most commonly used in `super().__init__(...)` to run the parent's setup code.

**isinstance** is a built-in function that checks whether an object is an instance of a given class or one of its child classes, such as `isinstance(rex, Animal)`.

**polymorphism** is the ability for different classes to respond to the same method call in their own ways, such as a list containing both `Dog` and `Cat` instances where calling `pet.speak()` does the right thing for each one.

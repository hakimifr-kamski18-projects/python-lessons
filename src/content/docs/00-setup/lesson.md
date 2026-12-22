---
title: Unit 00 — Getting Python to say something
sidebar:
  label: Lesson
  order: 1
---

**Example files for this unit:** [`hello.py`](/code/00-setup/hello.py), [`broken.py`](/code/00-setup/broken.py)

**Prerequisites:** A code editor with Python already installed and working.

Before you write any real programs, you need two things to feel completely routine. First, you need to be able to type code into a file, run it, and see its output. Second, you need to be able to read an error message without panicking. This unit covers both.

## 1. Checking your editor

This course assumes you already have a code editor (such as VS Code) with Python set up. Before you start the exercises, check three quick things in your editor so they do not trip you up later.

1. **The Run button works.** Open any `.py` file and click Run. If nothing happens or you cannot find the button, sort that out before going any further, since every unit in the course relies on it.
2. **You can open the Python console.** Sometimes called the REPL or shell, this is a small interactive prompt built into your editor. In VS Code, open the command palette (`Ctrl+Shift+P` on Windows/Linux or `Cmd+Shift+P` on macOS) and run `Python: Start REPL`.
3. **Running a file uses the file's own folder.** Later in the course (especially in Unit 09 when you read data files), your code will look for files sitting right next to your script. In VS Code, enabling the `python.terminal.executeInFileDir` setting makes sure this works automatically.

If you run into trouble on Windows, the most common issue is that the "Add Python to PATH" checkbox was left unchecked during installation, which prevents the editor from finding Python. Reinstalling Python with that box ticked usually fixes it. You may also notice that Windows uses the command `python` while macOS and Linux usually use `python3`. You will not need to type either command during this course because your editor's Run button handles it for you, though you will see those names in error messages and online examples.

## 2. What a program actually is

A program is a list of instructions that the computer follows from top to bottom. The computer has no judgement and no common sense. It carries out your exact instructions in order, and it gets confused in the exact same ways an overly literal person would.

That simple idea will save you a lot of frustration. When your code goes wrong, the computer has not broken or decided to ignore you. It did exactly what your instructions told it to do. Your job when debugging is simply to figure out which instruction said something different from what you meant.

## 3. Your first program

Create a folder called `python-work` somewhere easy to find, such as your home folder or Documents, and keep all of your course files there. Inside that folder, create a new file named `hello.py` (the `.py` extension tells your editor it is a Python file) and type this line by hand:

```python
print("Hello, world!")
```

Save the file and click the **Run** button.

If `Hello, world!` appears in your editor's output or terminal panel at the bottom of the window, you have already cleared the biggest hurdle of getting started. Notice two important things about what just happened:

- **Where output goes.** The panel where `Hello, world!` appeared is where every piece of program output and every error message in this course will show up.
- **Every run starts fresh.** Click Run a second time and Python executes the entire file again from top to bottom, remembering nothing from the previous run.

Try changing the message inside the quotes and running the file again. Then add a second `print()` line underneath and predict what will appear before you click Run.

You can also open [`hello.py`](/code/00-setup/hello.py) to see a few small experiments worth trying one at a time, such as deleting a closing parenthesis, deleting a closing quote, removing both parentheses (`print "hello"`), or capitalising the `P` (`Print("hello")`). Each one triggers a different error message, which brings us to how to read them.

## 4. The console vs. a Python file

Your editor gives you two places to run Python code, and they serve different purposes.

The **console** (or REPL) shows a `>>>` prompt where you can type a single line of Python, press Enter, and see the result right away. It works nicely as a quick scratchpad or calculator:

```text
>>> 2 + 3
5
>>> "hello" + " world"
'hello world'
>>> 7 * 6
42
```

A **`.py` file** is where you write programs you want to keep and run again. The console forgets everything the moment you close it, whereas a file stays saved on your machine.

Keep two differences in mind when moving between them:

- **Never put `>>>` in a file.** The `>>>` prompt is just the console telling you it is ready for input. You never type it yourself, and if you copy a line that includes `>>>` into a `.py` file, Python will stop with a `SyntaxError`.
- **Files need `print()` to show output.** In the console, typing `2 + 3` immediately displays `5`. In a `.py` file, Python calculates `2 + 3` silently and displays nothing unless you wrap it in `print(2 + 3)`.

## 5. Comments

A **comment** is a note written for human readers. Anything on a line after a `#` symbol is completely ignored by Python.

```python
# This is a comment. Python will not run this line.
print("But this line runs.")
```

In VS Code, you can quickly toggle a comment on the current line with `Ctrl+/` (or `Cmd+/` on macOS).

Good comments explain *why* something is written a certain way, not *what* the code obviously does. Writing `# this prints hello` above `print("hello")` only adds clutter because anyone reading the code can already see that. Save comments for decisions or context that would not be obvious when you come back to the file months later:

```python
# Store prices in cents to avoid rounding issues with decimals
price = 1999
```

## 6. Reading your first error message

Every programmer sees error messages all day long. An error message is not a sign that you broke anything; it is Python telling you where it got stuck and why.

Open [`broken.py`](/code/00-setup/broken.py), save a copy in your `python-work` folder, and run it. It fails on purpose with output that looks like this:

```text
  File "broken.py", line 10
    print("Line two)
          ^
SyntaxError: unterminated string literal (detected at line 10)
```

Read Python error messages from the bottom up:

1. **Start with the last line.** It names the error type (`SyntaxError`) and describes what went wrong (`unterminated string literal`, meaning a piece of text in quotes never had a closing quote).
2. **Look at the `File` line above it.** It gives you the file name and the exact line number where Python noticed the problem.
3. **Check the code snippet and the caret (`^`).** Python prints the offending line and places a `^` mark to point at the spot it is complaining about. The exact caret placement can vary slightly between Python versions, so treat the last line as your main clue.
4. **Go to that line in your file, form a hypothesis, fix it, and run the file again.**

### Syntax errors vs. runtime errors

Look closely at what happened when you ran `broken.py`. Line 9 (`print("Line one")`) is completely valid Python, yet `"Line one"` never appeared in the output.

That happens because of the difference between two broad categories of errors:

- A **syntax error** (`SyntaxError`) means Python could not understand the structure of your file at all, so it refused to start running the program. Not even the valid lines above the mistake run.
- A **runtime error** (such as a `NameError` when you misspell `print` as `Print`) happens *while* the program is already running. Python understands the syntax, starts executing from the top, and only stops when it reaches the broken line, printing a **traceback** showing where it failed.

Reading the error type at the bottom right away tells you which situation you are in, which makes tracking down bugs much faster.

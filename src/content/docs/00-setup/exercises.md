---
title: Unit 00 exercises
sidebar:
  label: Exercises
  order: 2
---

These exercises focus on getting a file to run and getting comfortable reading error messages. Work through them in order.

---

## 1. Get a program to run

Make a new file called `hello.py` inside your `python-work` folder (the name must end in `.py`). Type this line by hand rather than copying and pasting:

```python
print("Hello, world!")
```

Save the file and click your editor's **Run** button. Then answer these questions for yourself:

1. Where did the output appear in your editor?
2. Click Run a second time. What happens?
3. Change the message inside the quotes to your own name and run it again.

---

## 2. Use the Python console as a calculator

Open the Python console (REPL) in your editor. In VS Code, press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS), type `Python: Start REPL`, and press Enter.

Type each of these expressions at the `>>>` prompt (do not type the `>>>` yourself) and write down the answers:

```text
12 + 30
100 - 45
7 * 8
10 / 4
2 ** 10
```

Then answer two quick questions in your own words:

- What did `10 / 4` give you, and did the result surprise you?
- What do you think the `**` operator does?

---

## 3. Write your first multi-line file

Create a new file called `about_me.py` and type this by hand, filling in your own details:

```python
print("My name is ...")
print("I am learning Python")
print("My favourite food is ...")
```

Save the file, click Run, and make sure all three lines appear in the output.

---

## 4. Break it on purpose

Make each of the changes below in `about_me.py`, one at a time, undoing each change before trying the next. Before you click Run, write down what you predict will happen. After you run it, read the last line of the error message and note what actually happened.

| Change | Your prediction | What actually happened |
| --- | --- | --- |
| Delete the closing `)` on the second `print` | | |
| Delete the closing `"` on the second `print` | | |
| Remove both parentheses so it reads `print "hello"` | | |
| Capitalise the `P` so it reads `Print` | | |

---

## 5. Read an error without panicking

Create a file called `broken.py` in your folder, copy the code from [`broken.py`](/code/00-setup/broken.py) into it, save it, and click Run. It will fail on purpose.

Before fixing anything, answer these four questions:

1. What does the last line of the error say, word for word?
2. Which file and line number does it point to?
3. Look at that line in your editor. What is missing?
4. Why was `"Line one"` never printed?

Now fix the mistake and run the file again to confirm all three lines print.

---

## 6. The comment test

Add a comment to `about_me.py` explaining why you chose your favourite food, for example:

```python
# I like noodles because they are quick
```

Run the file to confirm nothing changed. Next, delete the `#` at the start of that line and run the file again. What happens, and why? Once you have read the error, put the `#` back.

---

## 7. From scratch, with no notes

Close all open files in your editor. Without looking back at your earlier code, create a brand-new file called `three_lines.py` that prints three different lines, and run it.

If you had to look something up, that is completely fine. Just make a mental note of what you needed to check so you can practise it.

---

## Stretch

Create a file called `shout.py` that uses several `print()` calls to draw a small picture made of keyboard characters, such as a house or a face, and make sure it runs without errors.

Next, try to print a sentence that contains double quotes inside the text, such as:

```text
She said "hello"
```

Putting double quotes directly inside double quotes will not work the way you might expect. See if you can figure out how to make Python print it cleanly. Hint: think about what other quote character you could use to wrap the text.

---

## Check yourself

Before moving on to Unit 01, make sure you can do these without looking at your notes:

- Create a blank `.py` file, write a short program, and run it with the Run button.
- Explain the difference between the Python console and a `.py` file.
- Read an error message from the bottom up to find the error type, file name, and line number.

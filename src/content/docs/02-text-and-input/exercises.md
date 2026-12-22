---
title: Unit 02 exercises
sidebar:
  label: Exercises
  order: 2
---

Predict what each snippet will do before running it, and remember to convert user input before doing arithmetic with it. Two exercises below preview `if` and `==` from Unit 03; for now, copy those `if` lines as written and focus on the string handling.

---

## Warm-ups

### 2.1 What type comes back?

For each line, write down whether `value` is a `str`, `int`, or `float`, then verify with `type()`:

```python
value = input("Type something: ")
```

```python
value = int(input("Type something: "))
```

```python
value = float(input("Type something: "))
```

```python
value = str(input("Type something: "))
```

The fourth line is a small trick question. Think about why before running it.

### 2.2 Predict the slicing

```python
word = "elephant"
```

Write down what each expression produces before checking it in Python:

- `len(word)`
- `word[0]`
- `word[-1]`
- `word[2:5]`
- `word[:4]`
- `word[4:]`
- `word[100:200]`

### 2.3 Predict the methods

```python
text = " Hello World "
```

Write down what each expression returns, paying close attention to whether spaces remain at the start or end:

- `text.strip()`
- `text.lower()`
- `text.strip().lower()`
- `text.lower().strip()`
- `text.replace("World", "there")`
- `text.strip().count("l")`

### 2.4 Spot the bug

This snippet is meant to check whether the user typed `yes`, but it sometimes fails even when the user thinks they typed `yes`. Explain why and fix it:

```python
answer = input("Continue? ")
if answer == "yes":
    print("Continuing")
```

Hint: try `print(repr(answer))` to see the exact characters stored in `answer`.

---

## Core

### 2.5 Name badge

Ask for a first name and a last name, then print a badge like this:

```text
============================
  ADA LOVELACE
  ada.lovelace@example.com
============================
```

The top and bottom borders are 28 equals signs (try using string repetition with `*`). The full name should be uppercase, and the email should be `firstname.lastname@example.com` in all lowercase. Test it with `Ada` and `Lovelace`.

### 2.6 Mad libs

Ask the user for a noun, a verb, and an adjective, then print a silly sentence using all three.

Example:

```text
Enter a noun: bicycle
Enter a verb: dance
Enter an adjective: sleepy
The sleepy bicycle likes to dance in the rain.
```

### 2.7 Rectangle

Ask for the width and height of a rectangle. Calculate and print both the area and the perimeter, each clearly labelled and rounded to one decimal place.

Test your program with `2.5` and `4` to make sure decimal inputs work properly.

### 2.8 Age calculator

Ask for a name and a birth year. Print how old the person will be in 2030, and how old they turned in 2020 (ignoring exact birthdays).

### 2.9 Initials

Ask for a full name such as `ada lovelace` and print the initials in uppercase: `A.L.`

Use `split()` to separate the name into parts, then index into those parts. Write a version for two names first, then adapt it to handle three names such as `ada king lovelace`.

### 2.10 Word count

Ask the user for a sentence. Print its character count, its word count, and the sentence converted to title case.

Test it with this sentence to check your numbers:

```text
the quick brown fox jumps over the lazy dog
```

### 2.11 Username generator

Ask for a full name and a favourite number. Build a lowercase username made from the first letter of the first name, the entire last name, and the number. For `Anna Smith` and `42`, the result should be `asmith42`.

---

## Stretch

### 2.12 Sentence surgery

Ask the user for a sentence. Print three things:

1. The sentence with every space replaced by an underscore.
2. The sentence in title case.
3. How many times the letter `e` appears.

### 2.13 Acronym

Ask for an organisation name such as `North Atlantic Treaty Organization` and print its uppercase acronym (`NATO`).

You have not covered loops yet (that is Unit 04), so solve this with `split()` and indexing assuming a four-word input.

### 2.14 Palindrome check

Ask the user for a word and check whether it reads the same backwards (`racecar` and `level` do; `hello` does not).

Hint: a slice can take a third number for the step size, such as `word[::2]` to take every second character. Experiment with a negative step in the console to reverse a string, then explain in your own words why it works. You can print `reversed_word == word`, or copy an `if`/`else` check from Unit 03.

### 2.15 The invisible bug

Write a program that asks the user to type the word `magic`, then checks whether their answer equals `"magic"` (using `print(answer == "magic")` or an `if`/`else`).

Run your program and type `magic` followed by two spaces. Watch it report the wrong result, then fix your program so trailing spaces and capitalisation do not break it. Write one sentence explaining why bugs like this are harder to spot than crashes.

---

## Check yourself

Before starting Unit 03, make sure you can do these without looking at your notes:

- Ask the user for a number, convert it properly, and use it in arithmetic.
- Explain why `input()` needs conversion and how `type()` helps you verify it.
- Slice the first three characters (or last three characters) from a string.
- Clean up messy user input with `strip()` and `lower()`.
- Split a sentence into words and join them back together with a different separator.

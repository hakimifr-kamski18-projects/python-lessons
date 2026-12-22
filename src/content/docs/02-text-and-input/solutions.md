---
title: Unit 02 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 2.1 What type comes back?

```python
value = input("...")          # str, always, no matter what the user types
value = int(input("..."))     # int (or ValueError if input is not a whole number)
value = float(input("..."))   # float (or ValueError if input is not a number)
value = str(input("..."))     # str (redundant)
```

The trick on the fourth line is that `input()` already returns a `str`, so wrapping it in `str()` does nothing at all.

### 2.2 Predict the slicing

```python
word = "elephant"
# Positive:  0  1  2  3  4  5  6  7
# Letters:   e  l  e  p  h  a  n  t
```

| Expression | Result | Why |
| --- | --- | --- |
| `len(word)` | `8` | 8 characters in total |
| `word[0]` | `'e'` | First character (index 0) |
| `word[-1]` | `'t'` | Last character |
| `word[2:5]` | `'eph'` | Indices 2, 3, and 4 (stops before 5) |
| `word[:4]` | `'elep'` | From start up to index 4 |
| `word[4:]` | `'hant'` | From index 4 through the end |
| `word[100:200]` | `''` | Slices past the end return an empty string without raising an error |

If you predicted `'epha'` for `word[2:5]`, remember that `stop` is exclusive: index `5` (`'a'`) is not included.

### 2.3 Predict the methods

```python
text = " Hello World "
```

| Expression | Result |
| --- | --- |
| `text.strip()` | `'Hello World'` |
| `text.lower()` | `' hello world '` |
| `text.strip().lower()` | `'hello world'` |
| `text.lower().strip()` | `'hello world'` |
| `text.replace("World", "there")` | `' Hello there '` |
| `text.strip().count("l")` | `3` |

Notice that `strip().lower()` and `lower().strip()` give the same result here because `strip()` only touches outer spaces while `lower()` only changes letters. With other method pairs (such as `lower()` and `title()`), order does change the output. Also note that `count("l")` finds 3 occurrences in total: two in `Hello` and one in `World`.

### 2.4 Spot the bug

`answer == "yes"` requires an exact character-for-character match. If the user accidentally types `"yes "` with a trailing space, or `"Yes"` with a capital letter, the check fails even though it looks right on screen.

Printing `repr(answer)` reveals the hidden spaces (`'yes '`). Cleaning the input with `.strip().lower()` fixes both issues:

```python
answer = input("Continue? ").strip().lower()
if answer == "yes":
    print("Continuing")
```

---

## Core

### 2.5 Name badge

```python
first = input("First name: ").strip()
last = input("Last name: ").strip()

full_name = f"{first} {last}".upper()
email = f"{first}.{last}@example.com".lower()

print("=" * 28)
print(f"  {full_name}")
print(f"  {email}")
print("=" * 28)
```

Output for `Ada` and `Lovelace`:

```text
============================
  ADA LOVELACE
  ada.lovelace@example.com
============================
```

`"=" * 28` builds the border using string repetition instead of typing 28 equals signs by hand, and calling `.lower()` on the entire formatted email string handles both names in one step.

### 2.6 Mad libs

```python
noun = input("Enter a noun: ").strip()
verb = input("Enter a verb: ").strip()
adjective = input("Enter an adjective: ").strip()

print(f"The {adjective} {noun} likes to {verb} in the rain.")
```

Calling `.strip()` on each input ensures stray spaces around the user's words do not create awkward double spaces in the final sentence.

### 2.7 Rectangle

```python
width = float(input("Width: "))
height = float(input("Height: "))

area = width * height
perimeter = 2 * (width + height)

print(f"Area: {area:.1f}")
print(f"Perimeter: {perimeter:.1f}")
```

For `2.5` and `4`, this prints `Area: 10.0` and `Perimeter: 13.0`.

Using `float()` instead of `int()` is essential here because `int("2.5")` raises a `ValueError`. Also watch the parentheses in `2 * (width + height)`: writing `2 * width + height` without parentheses multiplies only `width` by 2 and gives `9.0` instead of `13.0`.

### 2.8 Age calculator

```python
name = input("Name: ").strip()
birth_year = int(input("Birth year: "))

age_2030 = 2030 - birth_year
age_2020 = 2020 - birth_year

print(f"{name.title()}, in 2030 you will be {age_2030}.")
print(f"In 2020 you turned {age_2020}.")
```

### 2.9 Initials

Two-name version:

```python
full_name = input("Full name: ").strip()
parts = full_name.split()

first_initial = parts[0][0].upper()
last_initial = parts[1][0].upper()

print(f"{first_initial}.{last_initial}.")
```

Read `parts[0][0]` from left to right: `parts[0]` grabs the first word from the list, and `[0]` grabs the first character of that word.

Three-name version:

```python
full_name = input("Full name: ").strip()
parts = full_name.split()

first_initial = parts[0][0].upper()
middle_initial = parts[1][0].upper()
last_initial = parts[2][0].upper()

print(f"{first_initial}.{middle_initial}.{last_initial}.")
```

Notice that each version only works for its fixed number of names (entering fewer names causes an `IndexError`). Handling any number of names cleanly requires a `for` loop, which you will learn in Unit 04.

### 2.10 Word count

```python
sentence = input("Enter a sentence: ").strip()
words = sentence.split()

print(f"Characters: {len(sentence)}")
print(f"Words: {len(words)}")
print(f"Title case: {sentence.title()}")
```

For `the quick brown fox jumps over the lazy dog`, this outputs `43` characters (including the 8 spaces between words) and `9` words.

### 2.11 Username generator

```python
full_name = input("Full name: ").strip()
number = input("Favourite number: ").strip()

parts = full_name.split()
first_initial = parts[0][0]
last_name = parts[1]

username = f"{first_initial}{last_name}{number}".lower()

print(f"Your username is {username}")
```

For `Anna Smith` and `42`, this prints `Your username is asmith42`.

Notice that `number` stays a `str` here on purpose: we are never doing arithmetic with it, only placing it into a string of text. Converting it to `int` is unnecessary unless you actually need to calculate with it.

---

## Stretch

### 2.12 Sentence surgery

```python
sentence = input("Enter a sentence: ").strip()

print(sentence.replace(" ", "_"))
print(sentence.title())
print(f"e appears: {sentence.count('e')}")
```

Keep in mind that `count("e")` is case-sensitive and ignores capital `E`. To count both `'e'` and `'E'`, lowercase the sentence first: `sentence.lower().count("e")`.

### 2.13 Acronym

```python
org = input("Organisation: ").strip()
parts = org.split()

acronym = parts[0][0] + parts[1][0] + parts[2][0] + parts[3][0]
print(acronym.upper())
```

For `North Atlantic Treaty Organization`, this prints `NATO`. In Unit 04, you will be able to rewrite this with a loop so it works for an organisation name of any length.

### 2.14 Palindrome check

```python
word = input("Enter a word: ").strip().lower()
reversed_word = word[::-1]

print(f"{word} backwards is {reversed_word}")
if reversed_word == word:
    print("That is a palindrome")
else:
    print("That is not a palindrome")
```

In `word[::-1]`, omitting `start` and `stop` while setting `step` to `-1` tells Python to start at the end of the string and step backwards one character at a time all the way through index `0`, producing a reversed copy. Lowercasing with `.lower()` ensures words like `Racecar` are recognised as palindromes too.

### 2.15 The invisible bug

```python
answer = input("Type the word magic: ")

if answer.strip().lower() == "magic":
    print("Correct!")
else:
    print("Wrong, try again")
```

Without `.strip()`, typing `"magic  "` fails the equality check silently with no error message or line number pointing to the problem. Debugging tools like `repr(answer)` and `len(answer)` let you expose invisible whitespace immediately, and calling `.strip()` on `input()` prevents the issue in the first place.

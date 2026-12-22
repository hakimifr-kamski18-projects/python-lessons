---
title: Unit 06 Solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 6.1 Predict the output

Part A:

```python
numbers = [10, 20, 30, 40, 50]
```

| Expression | Result |
| --- | --- |
| `numbers[0]` | `10` |
| `numbers[-1]` | `50` |
| `numbers[1:3]` | `[20, 30]` |
| `len(numbers)` | `5` |
| `numbers[2]` | `30` |
| `20 in numbers` | `True` |
| `sum(numbers)` | `150` |

`numbers[1:3]` includes index `1` (`20`) and index `2` (`30`), stopping before index `3`.

Part B:

```python
letters = ["a", "b", "c", "d", "e", "f"]
```

| Expression | Result | Why |
| --- | --- | --- |
| `letters[1:4]` | `['b', 'c', 'd']` | Indices `1`, `2`, `3` (`4` is excluded). |
| `letters[:3]` | `['a', 'b', 'c']` | Starts at `0`, stops before `3`. |
| `letters[3:]` | `['d', 'e', 'f']` | Starts at `3`, runs to the end. |
| `letters[-3:]` | `['d', 'e', 'f']` | Starts three from the end, runs to the end. |
| `letters[:-2]` | `['a', 'b', 'c', 'd']` | Starts at `0`, stops before `-2` (`'e'`). |
| `letters[-4:-1]` | `['c', 'd', 'e']` | Starts at `-4` (`'c'`), moves right, stops before `-1` (`'f'`). |
| `letters[::2]` | `['a', 'c', 'e']` | Whole list, stepping by `2`. |
| `letters[4:1:-1]` | `['e', 'd', 'c']` | Starts at `4`, steps backwards to `3` and `2`, stops before `1`. |
| `letters[4:0:-1]` | `['e', 'd', 'c', 'b']` | Stops before `0`, so `'a'` is excluded. |
| `letters[4::-1]` | `['e', 'd', 'c', 'b', 'a']` | Omitting `stop` with a negative step includes index `0`. |
| `letters[1:4:-1]` | `[]` | Walking backwards from `1` can never reach `4`. |
| `letters[::-1]` | `['f', 'e', 'd', 'c', 'b', 'a']` | Omitted bounds flip for `-1`: end down through index `0`. |
| `letters[::-2]` | `['f', 'd', 'b']` | Every second item starting from the last element. |

### 6.2 Predict the mutation

```python
a = [1, 2, 3]
a.append(4)
print(a)        # [1, 2, 3, 4]
```

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)        # [1, 2, 3, 4]
```

```python
a = [1, 2, 3]
b = a[:]
b.append(4)
print(a)        # [1, 2, 3]
```

In the second snippet, `b = a` does not create a copy; both `a` and `b` refer to the exact same list, so modifying the list through `b` changes what `a` sees. In the third snippet, `a[:]` creates a brand-new list with the same elements, leaving `a` independent of `b`.

Numbers behave differently because integers are immutable:

```python
a = 5
b = a
b = 6
print(a)        # 5
```

Assigning `b = 6` points `b` to a new integer without changing `a`. Lists are mutable, so `b.append(4)` modifies the shared list in place instead of creating a new one.

### 6.3 Spot the bug

```python
names = []
names = names.append("Ada")
names = names.append("Grace")
print(len(names))
```

This crashes on the third line with `AttributeError: 'NoneType' object has no attribute 'append'`. Because `append()` modifies the list in place and returns `None`, the line `names = names.append("Ada")` overwrites `names` with `None`. Calling `.append()` on `None` then fails.

Remove the reassignments so `append()` simply mutates `names`:

```python
names = []
names.append("Ada")
names.append("Grace")
print(len(names))   # 2
```

This is the opposite of Unit 02, where `name = name.upper()` was necessary because strings are immutable and `upper()` returns a new string. Whenever you are unsure whether a method modifies an object in place or returns a new value, check by printing its return value.

### 6.4 Identify the error

```python
names[2]               # IndexError: list index out of range
names.index("Alan")    # ValueError: 'Alan' is not in list
names.remove("Alan")   # ValueError: list.remove(x): x not in list
```

Exact `ValueError` wording can vary slightly across Python versions, so focus on the exception type and cause. `IndexError` means the requested index does not exist in the list, whereas `ValueError` means the call was valid but the requested value could not be found (just like `int("hello")` in Unit 02).

Notice that in the second and third snippets, the exception is raised before `print()` even runs.

### 6.5 Sort or reverse

```python
numbers = [5, 2, 9, 1, 7]
numbers.reverse()
print(numbers)      # [7, 1, 9, 2, 5]
```

The list is not sorted. Here is how the three operations differ:

- `numbers.reverse()` flips the existing order in place and returns `None`.
- `numbers.sort(reverse=True)` sorts the list in descending order (`[9, 7, 5, 2, 1]`) in place and returns `None`.
- `numbers[::-1]` returns a **new** list with the existing order reversed, leaving `numbers` untouched.

## Core

### 6.6 Shopping list

```python
shopping = []

while True:
    item = input("Item (or 'done' to finish): ").strip()

    if item.lower() == "done":
        break

    if item:
        shopping.append(item)

print()
print(f"You have {len(shopping)} items:")
for item in shopping:
    print(f" - {item}")

print()
print("In alphabetical order:")
for item in sorted(shopping):
    print(f" - {item}")
```

The `if item:` check skips blank entries if the user accidentally presses Enter, because an empty string is falsy in Python. Using `sorted(shopping)` instead of `shopping.sort()` keeps the original entry order intact while displaying the alphabetical order.

### 6.7 Grades

```python
how_many = int(input("How many students? "))
scores = []

for i in range(how_many):
    score = float(input(f"Score {i + 1}: "))
    scores.append(score)

if scores:
    print(f"Highest: {max(scores):.1f}")
    print(f"Lowest: {min(scores):.1f}")
    print(f"Average: {sum(scores) / len(scores):.1f}")
else:
    print("No scores entered.")
```

Checking `if scores:` guards against a `ZeroDivisionError` (and a `ValueError` from `max()` / `min()`) when the user enters `0`. An empty list evaluates to `False`, so `if scores:` is a clean shorthand for `if len(scores) > 0:`.

### 6.8 Remove duplicates

```python
items = ["apple", "banana", "apple", "cherry", "banana", "apple"]

unique = []
for item in items:
    if item not in unique:
        unique.append(item)

print(unique)       # ['apple', 'banana', 'cherry']
```

Checking `if item not in unique:` ensures only the first occurrence of each element is kept, preserving the original order. For very large lists, scanning `unique` on every iteration gets slow; in Unit 08 you will see how dictionaries (and later sets) handle membership lookups much faster.

### 6.9 Reverse without `reverse()` or slicing

```python
items = ["a", "b", "c", "d", "e"]

reversed_items = []
for i in range(len(items) - 1, -1, -1):
    reversed_items.append(items[i])

print(reversed_items)   # ['e', 'd', 'c', 'b', 'a']
```

In `range(len(items) - 1, -1, -1)`:

- `len(items) - 1` starts at the last valid index (`4`).
- `-1` is the exclusive stop value, so the loop stops after index `0`.
- The final `-1` is the step, moving backwards by `1` each iteration.

A common mistake is writing `range(len(items), 0, -1)`, which starts out of range (`IndexError`) and stops before reaching index `0`. In everyday Python, `items[::-1]` does the exact same job in a single expression.

### 6.10 Largest value without `max()`

```python
numbers = [4, 7, 2, 9, 4]

if numbers:
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    print(biggest)
else:
    print("The list is empty.")
```

If you started with `biggest = 0` and passed `[-3, -7, -2]`, none of the elements would be greater than `0`, so the loop would wrongly report `0` as the largest number. Initializing `biggest` to `numbers[0]` avoids that bug because the starting candidate is guaranteed to be a real value from the list. Wrapping it in `if numbers:` protects `numbers[0]` from raising an `IndexError` on an empty list.

### 6.11 Word lengths

```python
sentence = input("Sentence: ").strip()
words = sentence.split()

lengths = []
for word in words:
    lengths.append(len(word))

print(f"Lengths: {lengths}")

if words:
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    print(f"Longest word: {longest}")
```

Finding the longest word is the exact same pattern as Exercise 6.10, except you compare `len(word)` instead of the values themselves. Using strict `>` means ties keep whichever word appeared first.

### 6.12 Filter and transform

```python
numbers = [4, -7, 2, 9, -4, 1, 8, -3]

result = []
for number in numbers:
    if number < 0:
        result.append(number ** 2)

print(result)       # [49, 16, 9]
```

This combines filtering (`if number < 0:`) and transforming (`number ** 2`) inside a single loop. Squaring a negative number produces a positive result. (As a small syntax note, if you ever square a literal negative number directly, write `(-7) ** 2`; without parentheses, `-7 ** 2` evaluates as `-(7 ** 2)` = `-49`. With a variable like `number ** 2`, Python squares the whole value stored in `number`.)

### 6.13 Insert and delete

```python
names = ["Ada", "Grace", "Alan", "Edsger", "Barbara"]

names.append("Donald")
names.insert(0, "Katherine")
names.remove("Alan")

last = names.pop()

print(f"Removed: {last}")
print(names)
print(len(names))
```

Keep in mind that `remove()` deletes only the **first** matching occurrence if a value appears more than once in the list, and raises a `ValueError` if the value is not found at all.

### 6.14 Sort by length

```python
words = ["apple", "banana", "cherry", "fig", "kiwi"]

print(sorted(words))                         # alphabetical
print(sorted(words, key=len))                # shortest first
print(sorted(words, key=len, reverse=True))  # longest first
```

Passing `key=len` tells `sorted()` to call `len()` on each element and compare those lengths rather than comparing the strings alphabetically. The second line prints `['fig', 'kiwi', 'apple', 'banana', 'cherry']`.

Notice that `"banana"` and `"cherry"` both have length `6`, and `"banana"` stays ahead of `"cherry"` because it came first in the original list. Python's sort is **stable**, meaning tied items keep their relative original order.

## Stretch

### 6.15 Report card

```python
names = []
scores = []

count = int(input("How many students? "))
for i in range(count):
    names.append(input(f"Name {i + 1}: ").strip())
    scores.append(float(input(f"Score {i + 1}: ")))

pairs = []
for i in range(len(names)):
    pairs.append([scores[i], names[i]])

pairs.sort(reverse=True)

print()
for pair in pairs:
    print(f"{pair[1]:<10} {pair[0]:>5.1f}")
```

Putting `scores[i]` first in each `[score, name]` pair makes `pairs.sort(reverse=True)` sort by score rather than alphabetically by name, because Python compares inner lists element by element from index `0`. In the f-string, `:<10` left-aligns the name in a 10-character column and `:>5.1f` right-aligns the score in a 5-character column with one decimal place.

### 6.16 Second largest

```python
numbers = [5, 5, 3]

biggest = numbers[0]
second = None

for number in numbers:
    if number > biggest:
        second = biggest
        biggest = number
    elif number < biggest:
        if second is None or number > second:
            second = number

print(second)       # 3
```

Starting `second` at `None` lets the code distinguish between "no second distinct value found yet" and any actual number. Whenever a new `biggest` is found, the previous `biggest` becomes `second`. The `elif number < biggest:` branch ignores duplicates of the largest value, which is why `[5, 5, 3]` produces `3` instead of `5`.

### 6.17 Merge two sorted lists

```python
a = [1, 4, 7, 10]
b = [2, 3, 8, 11]

merged = []
i = 0
j = 0

while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1

while i < len(a):
    merged.append(a[i])
    i += 1

while j < len(b):
    merged.append(b[j])
    j += 1

print(merged)       # [1, 2, 3, 4, 7, 8, 10, 11]
```

Because both inputs are already sorted, the smallest remaining item overall must be either `a[i]` or `b[j]`. Once one list runs out, the two cleanup loops copy whatever remains in the other list in order.

### 6.18 Run-length encoding

Encoding:

```python
text = "aaabbc"
encoded = ""

if text:
    current = text[0]
    count = 0

    for character in text:
        if character == current:
            count += 1
        else:
            encoded += current + str(count)
            current = character
            count = 1

    encoded += current + str(count)

print(encoded)      # a3b2c1
```

Because a run is only written out when a *different* character arrives, the final run has to be appended after the loop ends. The `if text:` guard prevents an `IndexError` on an empty string.

Decoding:

```python
encoded = "a3b2c1"
decoded = ""

for i in range(0, len(encoded), 2):
    character = encoded[i]
    count = int(encoded[i + 1])
    decoded += character * count

print(decoded)      # aaabbc
```

`range(0, len(encoded), 2)` steps through indices `0`, `2`, `4`, reading each character at `i` and its single-digit count at `i + 1`, then using string repetition (`character * count`). Note that this simple decoder assumes single-digit counts; supporting multi-digit counts like `"a12b3"` is a good extra challenge.

### 6.19 Slice expressions

```python
data = [10, 20, 30, 40, 50, 60, 70, 80]

print(data[2:6])       # [30, 40, 50, 60]
print(data[1:-1])      # [20, 30, 40, 50, 60, 70]
print(data[:-4:-1])    # [80, 70, 60]   (or data[-1:-4:-1] or data[7:4:-1])
print(data[::-3])      # [80, 50, 20]
print(data[3::-1])     # [40, 30, 20, 10]
```

Look closely at #3 and #5:

- For #3, `data[-1:-4:-1]` (or `data[:-4:-1]`) starts at the last element (`80`, index `-1`), steps backwards through `-2` (`70`) and `-3` (`60`), and stops before `-4` (`50`).
- For #5, `data[3::-1]` starts at index `3` (`40`) and omits `stop` so that index `0` (`10`) is included. Writing `data[3:0:-1]` would stop before index `0` and leave `10` out.

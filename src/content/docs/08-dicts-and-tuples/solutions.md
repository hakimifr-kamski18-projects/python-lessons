---
title: Unit 08 Solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 8.1 Predict the output

```python
person = {"name": "Ada", "age": 36, "city": "London"}
```

| Expression | Result |
| --- | --- |
| `person["name"]` | `'Ada'` |
| `len(person)` | `3` |
| `"age" in person` | `True` |
| `"Ada" in person` | `False` (`in` checks keys, not values) |
| `"Ada" in person.values()` | `True` (this checks the values) |
| `person.get("job")` | `None` |
| `person.get("job", "none")` | `'none'` |

Keep an eye on the two `in` checks. `"Ada" in person` is `False` because `"Ada"` is a value rather than a key, so checking values requires `.values()`. Also note that `len(person)` counts key-value pairs, which gives `3`.

### 8.2 Predict the output

```python
counts = {"a": 1, "b": 2}
counts["a"] += 1
counts["c"] = 3
print(counts)
```

Output:

```python
{'a': 2, 'b': 2, 'c': 3}
```

`counts["a"] += 1` reads the current value under `"a"`, adds `1`, and stores `2` back under `"a"`. Then `counts["c"] = 3` inserts a new key-value pair because `"c"` was not yet in the dictionary. Modern Python dictionaries preserve insertion order, so `"c"` appears at the end.

### 8.3 Unpacking

Output:

```
Ada 88
Grace 95
```

On its own, `pairs[0]` is the tuple `('Ada', 88)`. The loop header `for name, score in pairs:` iterates through each tuple and unpacks its two elements directly into `name` and `score`. If you want to see the raw tuples before unpacking, try `for item in pairs: print(item)`.

### 8.4 Find the bug

```python
scores = {"Ada": 88, "Grace": 95}
total = 0

for score in scores:
    total += score
```

This raises a `TypeError` for unsupported operand types for `+=`: `int` and `str`. Looping directly over a dictionary iterates over its keys, not its values, so `score` actually holds `"Ada"` on the first iteration. Naming the loop variable `score` made the bug harder to spot.

Fix 1, iterate over `.values()`:

```python
for score in scores.values():
    total += score
```

Fix 2, iterate over the keys and look up each value:

```python
for name in scores:
    total += scores[name]
```

Both work well. The first is cleaner when you only need the values, while the second is handy when you need the key too. You can also compute the same total in one expression with `sum(scores.values())`.

### 8.5 Find the bug, part two

```python
student = {"name": "Ada"}
student = student["age"] = 36
```

This fails with a `TypeError` stating that an `int` object does not support item assignment. Python evaluates chained assignments (`a = b = value`) from left to right, so it assigns `36` to `student` first. By the time it tries to run `student["age"] = 36`, `student` is the integer `36` rather than a dictionary.

Write two separate statements instead:

```python
student = {"name": "Ada"}
student["age"] = 36
```

---

## Core

### 8.6 Phone book

```python
phone_book = {
    "Ada": "555-0101",
    "Grace": "555-0102",
    "Alan": "555-0103",
}

while True:
    name = input("Name (or 'quit'): ").strip()

    if name.lower() == "quit":
        break

    if name in phone_book:
        print(f"{name}: {phone_book[name]}")
    else:
        print(f"No entry for {name}")

    print()
```

Checking `if name in phone_book:` lets you print a clear message when a name is missing instead of crashing with a `KeyError`. You could also write:

```python
    number = phone_book.get(name, "no entry")
    print(f"{name}: {number}")
```

That is shorter, though the `if`/`else` version gives you more control when you want different output formatting for found vs missing entries.

Notice also that lookups are case-sensitive: typing `"ada"` will not match `"Ada"`. If you want case-insensitive lookups, store all keys in lowercase and call `.lower()` on the user's input before looking it up.

### 8.7 Word count

```python
sentence = input("Sentence: ").lower()
words = sentence.split()

counts = {}

for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

for word, count in counts.items():
    print(f"{word} {count}")
```

Calling `.lower()` ensures `"The"` and `"the"` merge into the same key, and `.split()` with no arguments automatically ignores extra spaces at the ends or between words. If you want the words printed in alphabetical order, loop over `sorted(counts)` instead.

### 8.8 Two lists into a dictionary

```python
names = ["Ada", "Grace", "Alan"]
scores = [88, 95, 72]

result = {}

for i in range(len(names)):
    result[names[i]] = scores[i]

print(result) # {'Ada': 88, 'Grace': 95, 'Alan': 72}
```

Walking two lists at once is one of the genuine cases where an index loop is useful, because you need the same index `i` to pull matching elements from both lists. Later, in Unit 10, you will see an even shorter built-in way using `zip`:

```python
result = dict(zip(names, scores))
```

Looking back at exercise 6.15, keeping two parallel lists in step while sorting was awkward because names and scores really belong together. Storing them in a single dictionary or a list of dictionaries avoids that problem from the start.

### 8.9 Inventory

```python
inventory = {"apples": 5, "bananas": 3, "cherries": 12}

inventory["apples"] += 4
print(inventory)

del inventory["bananas"]
print(inventory)

inventory["dates"] = 7
print(inventory)

total = 0
for count in inventory.values():
    total += count

print(f"Total items: {total}") # 28
```

After the updates, `inventory` is `{'apples': 9, 'cherries': 12, 'dates': 7}`, and the total number of items is `28` (which you could also compute with `sum(inventory.values())`). Notice the distinction between `len(inventory)`, which is `3` (the number of distinct fruit types), and `total`, which is `28` (the total quantity of fruit).

### 8.10 Letter frequency

```python
text = input("Text: ").lower()

counts = {}

for character in text:
    if character == " ":
        continue
    if character in counts:
        counts[character] += 1
    else:
        counts[character] = 1

for letter in sorted(counts):
    print(f"{letter} {counts[letter]}")
```

For `"hello"`, this prints `e 1`, `h 1`, `l 2`, `o 1` in alphabetical order because `sorted(counts)` sorts the keys before looping.

If you want to ignore punctuation and digits in addition to spaces, replace the space check with `if character.isalpha():`. `.isalpha()` returns `True` only for letters, much like `.isdigit()` from Unit 04 checks for digits.

### 8.11 Votes

```python
votes = {}

while True:
    name = input("Candidate (or 'done'): ").strip()

    if name.lower() == "done":
        break

    if not name:
        continue

    votes[name] = votes.get(name, 0) + 1

print()
for name, count in votes.items():
    print(f"{name}: {count}")

# find the winner
if votes:
    top_count = 0
    for name, count in votes.items():
        if count > top_count:
            top_count = count

    winners = []
    for name, count in votes.items():
        if count == top_count:
            winners.append(name)

    if len(winners) == 1:
        print(f"\nWinner: {winners[0]}")
    else:
        print(f"\nTie between: {', '.join(winners)}")
```

Finding the highest vote count first and then collecting every candidate who matched `top_count` handles ties cleanly. A single pass that simply overwrote a `winner` variable whenever `count >= top_count` would silently pick only one of the tied candidates.

Inside the f-string on the last line, `', '` uses single quotes so they do not clash with the double quotes wrapping the f-string.

### 8.12 Grade book

```python
grades = {
    "Ada": {"maths": 90, "english": 85},
    "Grace": {"maths": 95, "english": 92},
}

student = input("Student: ").strip().title()
subject = input("Subject: ").strip().lower()
score = int(input("Score: "))

if student not in grades:
    grades[student] = {}

grades[student][subject] = score

print()
for name, subjects in grades.items():
    total = 0
    for subject, score in subjects.items():
        total += score
    average = total / len(subjects)
    print(f"{name}: average {average:.1f}")
```

The `if student not in grades:` guard creates an empty inner dictionary whenever a new student is entered, so that `grades[student][subject] = score` has a dictionary to write into. Calling `.title()` on student names and `.lower()` on subjects keeps the keys consistent so `"ada"` and `"Ada"` do not end up as two separate entries.

### 8.13 Sort by value

```python
scores = {"Grace": 95, "Ada": 88, "Alan": 72}

pairs = []
for name, score in scores.items():
    pairs.append([score, name])

pairs.sort(reverse=True)

for score, name in pairs:
    print(f"{name}: {score}")
```

Output:

```
Grace: 95
Ada: 88
Alan: 72
```

Python sorts lists of lists by comparing them element by element starting at index `0`, only looking at index `1` when the first elements are equal. Putting `score` first therefore sorts by score, whereas putting `name` first would sort alphabetically by name. Note that when two students tie on score, `reverse=True` also reverses the tie-breaking order of their names.

---

## Stretch

### 8.14 Group by first letter

```python
words = ["apple", "banana", "avocado", "cherry", "blueberry"]

groups = {}

for word in words:
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)

for letter in sorted(groups):
    print(f"{letter}: {', '.join(sorted(groups[letter]))}")
```

Output:

```
a: apple, avocado
b: banana, blueberry
c: cherry
```

Because each value in `groups` is a list of strings, you can sort each group and format it cleanly with `", ".join(...)`.

### 8.15 The most common word

```python
text = input("Text: ").lower()
counts = {}

for word in text.split():
    word = word.strip(".,!?;:")
    if word:
        counts[word] = counts.get(word, 0) + 1

pairs = []
for word, count in counts.items():
    pairs.append([count, word])

pairs.sort(reverse=True)

top_count, top_word = pairs[0]
print(f"Most common: {top_word} ({top_count} times)")

if len(pairs) > 1:
    second_count, second_word = pairs[1]
    print(f"Second: {second_word} ({second_count} times)")
```

`word.strip(".,!?;:")` strips those punctuation characters from both ends of a word, so `"dog."` becomes `"dog"`. A token like `"..."` becomes an empty string `""`, and `if word:` skips it because empty strings evaluate to `False`.

The `if len(pairs) > 1:` guard avoids an `IndexError` when the input contains only one unique word. Unpacking `pairs[0]` into `top_count, top_word` is also much easier to read than writing `pairs[0][1]` and `pairs[0][0]`.

Because `pairs.sort(reverse=True)` compares the second element when counts tie, tied words are ordered in reverse alphabetical order. If you wanted highest count first but normal A-to-Z alphabetical order for ties, you would need a custom sort key or a two-pass sort.

### 8.16 Invert a dictionary

```python
original = {"a": 1, "b": 2, "c": 3}

inverted = {}
for key, value in original.items():
    inverted[value] = key

print(inverted) # {1: 'a', 2: 'b', 3: 'c'}
```

If two keys share the same value, the later one overwrites the earlier one:

```python
original = {"a": 1, "b": 1}
inverted = {}
for key, value in original.items():
    inverted[value] = key

print(inverted) # {1: 'b'}
```

Because dictionary keys must be unique, assigning to `inverted[1]` a second time simply replaces `"a"` with `"b"`. If you want to preserve all keys that shared a value, map each inverted key to a list of original keys using the grouping pattern from exercise 8.14.

### 8.17 Combined word count

```python
def count_words(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts

first = count_words(input("First text: "))
second = count_words(input("Second text: "))

combined = dict(first)

for word, count in second.items():
    combined[word] = combined.get(word, 0) + count

print("\nCombined counts:")
for word in sorted(combined):
    print(f"{word}: {combined[word]}")

print("\nIn both:")
for word in sorted(combined):
    if word in first and word in second:
        print(word)
```

Notice `combined = dict(first)`, which creates a fresh copy of `first`. If you wrote `combined = first`, both variables would point to the exact same dictionary, and adding counts from `second` would mutate `first` too, breaking the `if word in first and word in second:` check at the end. That is the same aliasing pitfall you met with lists in Unit 06.

### 8.18 Word length histogram

```python
sentence = input("Sentence: ").strip()

lengths = {}

for word in sentence.split():
    length = len(word)
    lengths[length] = lengths.get(length, 0) + 1

for length in sorted(lengths):
    print(f"{length}: {'*' * lengths[length]}")
```

For `the quick brown fox`, this prints `3: **` and `5: **`. Dictionaries accept integer keys just as easily as strings, and `sorted(lengths)` sorts integers numerically (unlike string keys, where `"10"` would come before `"2"`).

### 8.19 Tuples as keys

```python
distances = {
    ("London", "Paris"): 344,
    ("Berlin", "Paris"): 878,
}

def distance(city_a, city_b):
    key = tuple(sorted([city_a, city_b]))
    return distances.get(key, "unknown")

print(distance("London", "Paris")) # 344
print(distance("Paris", "London")) # 344
print(distance("Paris", "Berlin")) # 878
print(distance("London", "Berlin")) # unknown
```

Dictionary lookups require an exact key match, so `("Paris", "London")` would not match `("London", "Paris")`. Normalizing the input by sorting the two city names alphabetically guarantees that both orders map to the exact same key, as long as the stored keys in `distances` follow the same convention.

Notice the `tuple(...)` call around `sorted([city_a, city_b])`. Because `sorted()` returns a list, trying to use it directly as a dictionary key raises `TypeError: unhashable type: 'list'`. Python computes a hash from a dictionary key's contents so it can find entries quickly; mutable objects like lists cannot be hashed because their contents could change after being inserted. Immutable tuples can be hashed, which is why they make valid dictionary keys.

---
title: Unit 08 - Dictionaries and tuples
sidebar:
  label: Lesson
  order: 1
---

Example files for this unit: [`dict_basics.py`](/code/08-dicts-and-tuples/dict_basics.py), [`dict_methods.py`](/code/08-dicts-and-tuples/dict_methods.py), [`dict_patterns.py`](/code/08-dicts-and-tuples/dict_patterns.py), and [`tuples.py`](/code/08-dicts-and-tuples/tuples.py). You can open them for reference, though every code snippet you need is also right here on this page.

Prerequisites: Unit 07 (functions and returning values).

Suppose you want to store the scores for five students. With lists alone (Unit 06), you have to keep two separate lists, one for names and one for scores, and rely on position `0` in one list always matching position `0` in the other. The moment you sort one list or delete an item from one without updating the other, your data silently falls out of sync.

A dictionary solves that problem by storing values under meaningful names rather than numeric positions.

## 1. What a dictionary is

A dictionary stores data as key-value pairs inside curly braces `{}`. Each key is the label you use to look something up, and each value is the data stored under that key.

```python
student = {
    "name": "Ada",
    "age": 36,
    "subject": "maths",
}
```

Keys are most often strings (though numbers and tuples work too), and values can be any type at all, including lists or other dictionaries.

Compare keeping two parallel lists with using a dictionary:

```python
# Using two parallel lists
names = ["Ada", "Grace"]
scores = [88, 95]

# Using a dictionary
scores = {"Ada": 88, "Grace": 95}
```

In the dictionary version, each name is attached directly to its score, so they can never drift apart.

## 2. Reading values and checking keys

Open [`dict_basics.py`](/code/08-dicts-and-tuples/dict_basics.py) if you want to run these examples directly. To read a value from a dictionary, put its key inside square brackets.

```python
student = {"name": "Ada", "age": 36, "subject": "maths"}

print(student["name"])      # Ada
print(student["age"])       # 36
```

If you ask for a key that does not exist, Python raises a `KeyError` and names the missing key right in the error message.

```python
print(student["colour"])     # KeyError: 'colour'
```

That makes `KeyError` unusually helpful compared to a list's `IndexError`, because when you misspell a key name, Python points straight at the typo.

### Using `.get()` when a key might be missing

When a missing key is a normal possibility rather than a bug, use the `.get()` method. It returns `None` if the key is absent, or a default value that you provide as a second argument, without raising an error.

```python
student = {"name": "Ada"}

print(student.get("name"))                 # Ada
print(student.get("colour"))               # None
print(student.get("colour", "unknown"))    # unknown
```

Use square brackets `student["name"]` when the key is supposed to exist and crashing immediately is the right way to catch a bug. Use `.get()` when a missing key is an expected case you want to handle gracefully. Using `.get()` everywhere to avoid crashes can quietly hide typos and missing data.

### Checking whether a key exists

The `in` operator checks whether a key is present in a dictionary.

```python
student = {"name": "Ada"}

print("name" in student)      # True
print("colour" in student)    # False
```

Watch out for one common trap: `in` checks the keys by default, not the values. `"Ada" in student` evaluates to `False` because `"Ada"` is a value. If you specifically want to check the values, use `.values()`.

```python
print("Ada" in student.values())    # True
```

## 3. Modifying a dictionary

Like lists, dictionaries are mutable, so you can add, update, and remove entries in place. You can follow along in [`dict_methods.py`](/code/08-dicts-and-tuples/dict_methods.py).

```python
student = {"name": "Ada"}

student["age"] = 36          # adds a new key
student["name"] = "Grace"    # updates an existing key
del student["age"]           # removes a key
```

Adding a new key and updating an existing key use the exact same syntax. If the key is already there, its value gets replaced; if not, a new entry is created.

Here are a few more methods and functions you will use regularly:

```python
student = {"name": "Ada", "age": 36}

print(len(student))          # 2 (number of key-value pairs)
print(student.keys())        # dict_keys(['name', 'age'])
print(student.values())      # dict_values(['Ada', 36])
print(student.items())       # dict_items([('name', 'Ada'), ('age', 36)])
```

The objects returned by `.keys()`, `.values()`, and `.items()` are view objects rather than plain lists, which is why they print as `dict_keys(...)`. They work directly in `for` loops, and if you ever need an actual list, you can convert them with `list(student.keys())`.

You can also remove a key and get its value back at the same time using `.pop()`.

```python
student = {"name": "Ada", "age": 36}
removed = student.pop("age")

print(removed)     # 36
print(student)     # {'name': 'Ada'}
```

## 4. Looping over a dictionary

Looping directly over a dictionary iterates through its keys.

```python
scores = {"Ada": 88, "Grace": 95, "Alan": 72}

for name in scores:
    print(name)
```

To iterate over the values instead, use `.values()`.

```python
for score in scores.values():
    print(score)
```

Most often, you want both the key and the value at the same time, which is what `.items()` is for.

```python
for name, score in scores.items():
    print(f"{name} scored {score}")
```

Each entry yielded by `.items()` is a `(key, value)` pair, and writing `for name, score in scores.items():` unpacks that pair straight into two variables on every iteration. You could also write `for item in scores.items():` and read `item[0]` and `item[1]`, though unpacking into named variables is much easier to read.

### A note on order

Modern Python dictionaries preserve the order in which keys were inserted. That is convenient, though if you specifically want alphabetical or sorted output, sort the keys explicitly with `sorted()`.

```python
for name in sorted(scores):
    print(f"{name} scored {scores[name]}")
```

## 5. The counting and grouping patterns

Open [`dict_patterns.py`](/code/08-dicts-and-tuples/dict_patterns.py). Counting how many times each item appears is one of the most useful patterns in all of Python.

```python
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]

counts = {}

for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

print(counts)     # {'apple': 3, 'banana': 2, 'cherry': 1}
```

The dictionary starts empty. The first time the loop sees `"apple"`, it is not in `counts`, so `counts["apple"]` is set to `1`. The second time, `"apple"` is already a key, so its count goes up to `2`, and so on.

Once that makes sense, you can write the same loop in two lines using `.get()`.

```python
counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1
```

Read that line as: look up the current count for `word` (defaulting to `0` if it is not there yet), add `1`, and store the new total back under `word`. Both versions do the exact same thing, so use whichever feels clearer to you.

### Grouping items into lists

A close cousin of counting is grouping, where each key maps to a list of matching items.

```python
words = ["apple", "avocado", "banana", "blueberry", "cherry"]

by_letter = {}

for word in words:
    first = word[0]
    if first not in by_letter:
        by_letter[first] = []
    by_letter[first].append(word)

print(by_letter)
# {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

The crucial step is creating the empty list the first time you see a new key. Once `by_letter[first]` exists as a list, you can append to it safely. You will use this "ensure the container exists, then add to it" pattern again and again.

## 6. Tuples

Open [`tuples.py`](/code/08-dicts-and-tuples/tuples.py). A tuple is an ordered sequence like a list, except that it is immutable. Once a tuple is created, you cannot change, add, or remove its elements.

```python
point = (3, 4)
print(point[0])       # 3
print(len(point))     # 2

# point[0] = 5        # TypeError: 'tuple' object does not support item assignment
```

Tuples are written with parentheses `()` instead of square brackets `[]`. You have already been using them without realizing it: in Unit 07, returning multiple values separated by commas created a tuple, and in Unit 01, swapping variables with `a, b = b, a` used tuple packing and unpacking.

```python
def min_and_max(numbers):
    return min(numbers), max(numbers)

low, high = min_and_max([3, 1, 4, 1, 5])
```

Unpacking works on any tuple (or list) as long as the number of variables on the left matches the number of items on the right.

```python
point = (3, 4)
x, y = point
```

### When to use a tuple instead of a list

If you are unsure, start with a list. Reach for a tuple when you have a small, fixed group of related values whose positions have a specific meaning, such as `(x, y)` coordinates, an `(r, g, b)` color, or a `(name, score)` pair. If you ever find yourself wanting to append or remove items, you want a list.

### One-item tuples

One small quirk of Python syntax is that parentheses are also used for grouping arithmetic expressions, so `(5)` is just the integer `5`, not a tuple. To make a tuple with a single item, include a trailing comma.

```python
single = (5)
print(type(single))          # <class 'int'>

actual_single = (5,)
print(type(actual_single))   # <class 'tuple'>
```

## 7. Choosing between lists, dictionaries, and tuples

When you sit down to represent data in a program, pick the structure that matches how you plan to use it.

- Use a list for an ordered collection of items of the same kind where you might add, remove, or reorder entries, such as a shopping list or a series of test scores.
- Use a dictionary when you want to look values up by a name or identifier, such as a phone book, a word-count table, or configuration settings.
- Use a tuple for a small, fixed group of values that belong together, such as `(x, y)` coordinates or multiple values returned from a function.

## 8. Combining data structures

Real programs almost always nest these structures inside one another. A list of dictionaries is one of the most common shapes you will ever work with, whether you are reading records from a file or fetching data from a web API.

```python
students = [
    {"name": "Ada", "score": 88},
    {"name": "Grace", "score": 95},
    {"name": "Alan", "score": 72},
]

for student in students:
    print(f"{student['name']} scored {student['score']}")
```

Notice the quotes inside the f-string: because the outer string uses double quotes, the dictionary keys inside the braces use single quotes (`student['name']`). Mixing outer and inner quotes prevents Python from thinking the string ended early.

You can also nest dictionaries inside dictionaries.

```python
grades = {
    "Ada": {"maths": 90, "english": 85},
    "Grace": {"maths": 95, "english": 92},
}

print(grades["Ada"]["maths"])     # 90
```

This works just like the double indexing you used on 2D grids in Unit 06 (`grid[2][1]`), except you are indexing by key names instead of row and column numbers.

## 9. Putting it together

Here is a word frequency counter that combines string cleanup, the counting pattern, and sorting pairs by value.

```python
text = input("Enter some text: ").lower()

words = text.split()
counts = {}

for word in words:
    word = word.strip(".,!?;:")
    if word:
        counts[word] = counts.get(word, 0) + 1

print(f"\n{len(counts)} different words\n")

pairs = []
for word, count in counts.items():
    pairs.append([count, word])

pairs.sort(reverse=True)

for count, word in pairs:
    print(f"{word:15} {count}")
```

Putting `count` first in each `[count, word]` pair makes `pairs.sort(reverse=True)` sort by count from highest to lowest, because Python compares lists element by element starting with the first item.

Try extending this program on your own: show only the ten most common words, skip very short words, count letters instead of words, or combine counts across two different pieces of text.

Now that you can represent structured data cleanly in memory, Unit 09 will show you how to read data from files, save it back to disk, and handle the errors that come with real-world I/O.

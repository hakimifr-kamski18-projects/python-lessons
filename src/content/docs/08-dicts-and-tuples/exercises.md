---
title: Unit 08 Exercises
sidebar:
  label: Exercises
  order: 2
---

Predict the output of each snippet before you run it, and check back with the [Lesson](/08-dicts-and-tuples/lesson/) whenever you need a refresher. For every coding exercise, pause first to decide whether a list, a dictionary, or a tuple is the right structure for the data.

---

## Warm-ups

### 8.1 Predict the output

```python
person = {"name": "Ada", "age": 36, "city": "London"}
```

Write down what each expression evaluates to:

- `person["name"]`
- `len(person)`
- `"age" in person`
- `"Ada" in person`
- `"Ada" in person.values()`
- `person.get("job")`
- `person.get("job", "none")`

### 8.2 Predict the output

```python
counts = {"a": 1, "b": 2}
counts["a"] += 1
counts["c"] = 3
print(counts)
```

### 8.3 Unpacking

```python
pairs = [("Ada", 88), ("Grace", 95)]
for name, score in pairs:
    print(name, score)
```

What does this print, and what does `pairs[0]` look like on its own?

### 8.4 Find the bug

This code is supposed to add up all the scores in the dictionary, but it crashes.

```python
scores = {"Ada": 88, "Grace": 95}
total = 0

for score in scores:
    total += score

print(total)
```

Explain what went wrong, then fix it in two different ways.

### 8.5 Find the bug, part two

```python
student = {"name": "Ada"}
student = student["age"] = 36
print(student)
```

Explain why this fails and write the corrected version.

---

## Core

### 8.6 Phone book

Store a few names and phone numbers in a dictionary. Ask the user for a name and print the corresponding number, or a message saying no entry was found.

Then wrap the lookup in a `while True` loop so the user can look up multiple numbers until they type `quit`.

### 8.7 Word count

Ask the user for a sentence, count how many times each word appears, and print the results one per line. For example, `the cat and the dog` should produce:

```
the 2
cat 1
and 1
dog 1
```

Lowercase the input first so that `The` and `the` count as the same word.

### 8.8 Two lists into a dictionary

Given these two lists, build a dictionary that pairs each name with its score.

```python
names = ["Ada", "Grace", "Alan"]
scores = [88, 95, 72]
```

The result should be `{"Ada": 88, "Grace": 95, "Alan": 72}`. You can use an index loop (`for i in range(len(names)):`) from Unit 06 to step through both lists together.

Then look back at exercise 6.15, where you kept two parallel lists in step. What data structure should you have used instead?

### 8.9 Inventory

Start with this dictionary:

```python
inventory = {"apples": 5, "bananas": 3, "cherries": 12}
```

Perform each of the following steps, printing the dictionary after each change:

- Add `4` to the apples.
- Sell all the bananas by removing the `"bananas"` key completely.
- Add a new entry `"dates"` with a quantity of `7`.
- Print the total number of pieces of fruit across the whole inventory (not the number of fruit types), using a loop over `.values()` and an accumulator from Unit 04.

### 8.10 Letter frequency

Ask the user for some text and count how many times each letter appears, ignoring case and ignoring spaces. For example, `hello` has `h: 1`, `e: 1`, `l: 2`, `o: 1`.

Print the letters and their counts in alphabetical order.

### 8.11 Votes

Write an election vote counter that asks for candidate names one at a time until the user types `done`. Print how many votes each candidate received and announce the winner.

Ties are possible, so decide how your program should handle a tie and implement that behavior.

### 8.12 Grade book

Store student marks across several subjects using nested dictionaries:

```python
grades = {
    "Ada": {"maths": 90, "english": 85},
    "Grace": {"maths": 95, "english": 92},
}
```

Let the user add a new subject score for an existing student or add a brand-new student, and then print every student along with their average score across subjects.

### 8.13 Sort by value

Take a dictionary of names and scores and print the entries sorted by score from highest to lowest.

Build a list of `[score, name]` pairs, sort it with `.sort(reverse=True)` (from Unit 06), and print each pair. Then explain why putting the score first makes the sort work as intended.

---

## Stretch

### 8.14 Group by first letter

Given a list of words, build a dictionary that groups them by their first letter. Whenever a letter is not yet in the dictionary, initialize it with an empty list `[]` before calling `.append()`.

```python
words = ["apple", "banana", "avocado", "cherry", "blueberry"]
```

Expected dictionary:

```python
{"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]}
```

Then print each group on its own line, sorted alphabetically.

### 8.15 The most common word

Take a longer piece of text and find the word that appears most often. Ignore case and strip punctuation from the ends of words using `word.strip(".,!?;:")`, skipping any word that becomes empty after stripping.

Once it works, answer two follow-up questions: what is the second most common word, and what happens if two words tie for the highest count?

### 8.16 Invert a dictionary

Given a dictionary, build a new dictionary where the keys and values are swapped.

```python
original = {"a": 1, "b": 2, "c": 3}
```

This should produce `{1: "a", 2: "b", 3: "c"}`.

Now think about what happens if two keys in `original` share the same value. Test it and explain the result.

### 8.17 Combined word count

Ask the user for two pieces of text and combine their word counts into a single dictionary, so a word appearing 3 times in the first text and 2 times in the second has a combined count of 5. Ignore case and trailing punctuation just as in exercise 8.15.

Then print only the words that appear in both texts.

### 8.18 Word length histogram

Ask for a sentence and build a dictionary where the keys are word lengths and the values are how many words have that length. For example, `the quick brown fox` gives `{3: 2, 5: 2}`.

Print the result as a simple bar chart with one `*` per word:

```
3: **
5: **
```

### 8.19 Tuples as keys

Dictionary keys do not have to be strings; they can also be tuples.

```python
distances = {
    ("London", "Paris"): 344,
    ("Berlin", "Paris"): 878,
}
```

Build a small distance table like this, storing each pair of cities in alphabetical order. Write a function that takes two city names in either order and returns the distance between them, or `"unknown"` if the pair is not in the dictionary. Both `distance("London", "Paris")` and `distance("Paris", "London")` should return `344`.

Hint: put the two city names into a fixed order (such as alphabetical) before looking them up so that both argument orders produce the same key. That technique is called normalizing.

---

## Check yourself

Try to do these without looking back at your notes.

- Create a dictionary, add and update entries, delete an entry, and look up values by key.
- Loop over a dictionary's keys, its values, and its key-value pairs.
- Explain the difference between `d["key"]` and `d.get("key")`.
- Count how many times each item appears in a list using a dictionary.
- Explain when a list, a dictionary, or a tuple is the best fit.

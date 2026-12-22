---
title: Unit 06 Exercises
sidebar:
  label: Exercises
  order: 2
---

Trace and predict the output of each snippet before running it. Whenever a list behaves differently from what you expected, print it after each step to see where your mental model diverged. Refer back to the [Unit 06 Lesson](/06-lists/lesson/) whenever you need a refresher.

## Warm-ups

### 6.1 Predict the output

Part A — Indexing and built-in operations:

```python
numbers = [10, 20, 30, 40, 50]
```

Predict what each expression evaluates to:

- `numbers[0]`
- `numbers[-1]`
- `numbers[1:3]`
- `len(numbers)`
- `numbers[2]`
- `20 in numbers`
- `sum(numbers)`

Part B — Slicing, negative indices, and negative steps:

```python
letters = ["a", "b", "c", "d", "e", "f"]
```

Predict what each slice produces before running it:

- `letters[1:4]`
- `letters[:3]`
- `letters[3:]`
- `letters[-3:]`
- `letters[:-2]`
- `letters[-4:-1]`
- `letters[::2]`
- `letters[4:1:-1]`
- `letters[4:0:-1]`
- `letters[4::-1]`
- `letters[1:4:-1]`
- `letters[::-1]`
- `letters[::-2]`

### 6.2 Predict the mutation

Predict what each of these three snippets prints, then run them to verify.

```python
a = [1, 2, 3]
a.append(4)
print(a)
```

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```

```python
a = [1, 2, 3]
b = a[:]
b.append(4)
print(a)
```

In one sentence, explain why the second and third snippets behave differently.

### 6.3 Spot the bug

```python
names = []
names = names.append("Ada")
names = names.append("Grace")
print(len(names))
```

This program crashes with an error. Explain why it fails and fix it.

### 6.4 Identify the error

Each of these snippets raises an exception. Predict which exception type each one raises and why.

```python
names = ["Ada", "Grace"]
print(names[2])
```

```python
names = ["Ada", "Grace"]
print(names.index("Alan"))
```

```python
names = ["Ada", "Grace"]
print(names.remove("Alan"))
```

### 6.5 Sort or reverse

```python
numbers = [5, 2, 9, 1, 7]
numbers.reverse()
print(numbers)
```

What does this print, and is the resulting list sorted? Explain the difference between `reverse()`, `sort(reverse=True)`, and `numbers[::-1]`.

## Core

### 6.6 Shopping list

Ask the user to enter shopping items one at a time until they type `done`. Then print the list in the order entered, the total number of items, and the items in alphabetical order. Use lowercase words when testing, because `sorted()` orders uppercase letters before lowercase ones.

You will need a `while True` loop with `break` from Unit 04.

### 6.7 Grades

Ask how many students there are, then ask for each student's score and store all the scores in a list. Print the highest score, the lowest score, and the average.

Use `max()` and `min()` for this version. (Exercise 6.10 asks you to find the highest value manually with a loop.)

### 6.8 Remove duplicates

Given a list with repeated items, build a new list containing each unique item in the order it first appeared:

```python
items = ["apple", "banana", "apple", "cherry", "banana", "apple"]
```

Your result should be `["apple", "banana", "cherry"]`.

Use a loop that checks whether each item is already in your new list before appending it. Do not use `sorted()`, since that would lose the original order.

### 6.9 Reverse without `reverse()` or slicing

Take a list and build a reversed copy without using `reverse()`, `reversed()`, or slicing (`[::-1]`). Instead, iterate backwards through the indices using `range()` with a negative step (from Unit 04).

### 6.10 Largest value without `max()`

Find the largest number in a list using a loop, without calling `max()`.

After you get it working, think about this edge case: if you initialized your `biggest` variable to `0`, what would happen if every number in the list were negative (such as `[-3, -7, -2]`)? Make sure your solution handles lists of negative numbers properly.

### 6.11 Word lengths

Ask the user for a sentence. Build a list containing the length of each word, then print the list of lengths and the longest word.

Example for `the quick brown fox`:

```text
Lengths: [3, 5, 5, 3]
Longest word: quick
```

If two words tie for longest, printing either one is fine.

### 6.12 Filter and transform

Start with this list:

```python
numbers = [4, -7, 2, 9, -4, 1, 8, -3]
```

Build a new list containing the squares of only the negative numbers. Your result should be `[49, 16, 9]`.

### 6.13 Insert and delete

Start with a list of five names, then perform these steps in order:

- Add a name to the end.
- Insert a name at the front.
- Remove a name by value.
- Remove the last name with `pop()` and print which name was removed.
- Print the final list and its length.

### 6.14 Sort by length

Take a list of words that is already in alphabetical order and print them sorted by length, shortest first, using `sorted()` with its `key` argument:

```python
sorted(words, key=len)
```

Run it, observe the output, and explain in your own words what `key=len` is telling `sorted()` to do.

## Stretch

### 6.15 Report card

Ask for student names and scores, storing the names in one list and the scores in another so that `names[i]` and `scores[i]` belong to the same student. Then print a report with one line per student, sorted by score from highest to lowest.

Example (exact spacing does not matter):

```text
Grace 95.0
Ada 88.0
Alan 72.0
```

Sorting one list on its own would break the alignment with the other list. One way to keep each name attached to its score is to build a list of `[score, name]` pairs, since Python sorts lists of lists by comparing the first element of each inner list first.

Notice how awkward it is to keep two parallel lists synchronized by index. Unit 08 introduces dictionaries, which provide a much cleaner solution.

### 6.16 Second largest

Find the second largest value in a list without sorting it and without using `max()`.

Watch out for duplicates: in `[5, 5, 3]`, the second largest value is `3`, not `5`.

### 6.17 Merge two sorted lists

Given two lists that are already sorted, build a single sorted list containing all their elements without using `sort()` or `sorted()`. Walk through each list once (using a separate loop at the end to copy any leftover elements is expected):

```python
a = [1, 4, 7, 10]
b = [2, 3, 8, 11]
```

The result should be `[1, 2, 3, 4, 7, 8, 10, 11]`.

Keep an index into each list, compare the two current items, append the smaller one, and advance that index. This is the merge step of merge sort, one of the classic sorting algorithms.

### 6.18 Run-length encoding

Given a string, compress it by replacing each consecutive run of the same character with the character followed by its count:

```text
"aaabbc" -> "a3b2c1"
```

Then write the reverse operation: given `"a3b2c1"`, reconstruct `"aaabbc"`. For decoding, you need to process two characters at a time, which you can do with `range(0, len(text), 2)`.

### 6.19 Slice expressions

Given `data = [10, 20, 30, 40, 50, 60, 70, 80]`, write a single slice expression for each of the following without modifying `data`:

1. The middle four items (`[30, 40, 50, 60]`).
2. Everything except the first and last items (`[20, 30, 40, 50, 60, 70]`).
3. The last three items in reverse order (`[80, 70, 60]`).
4. Every third item starting from the end (`[80, 50, 20]`).
5. The first half of the list reversed (`[40, 30, 20, 10]`).

## Check yourself

Try to do these without looking at your notes:

- Create a list, add and remove elements, and access items by positive and negative index.
- Slice a list with `start`, `stop`, and `step`, including negative indices and reversing with `[::-1]`.
- Iterate over a list to filter or transform it into a new list.
- Explain why `b = a` does not copy a list and how to make a real copy.
- Explain why `names = names.append("Ada")` causes an error.

When you are ready to check your work, head to the [Unit 06 Solutions](/06-lists/solutions/).

---
title: Unit 06 - Lists
sidebar:
  label: Lesson
  order: 1
---

Example files for this unit: [`list_basics.py`](/code/06-lists/list_basics.py), [`list_methods.py`](/code/06-lists/list_methods.py), [`list_loops.py`](/code/06-lists/list_loops.py), [`list_traps.py`](/code/06-lists/list_traps.py). Every code snippet you need is right here on the page, so you can either type them into your own file as you read or open the example files for reference.

In Unit 04, you wrote loops that accumulated a running total from a `range()`. Now imagine you need to ask the user for twenty different numbers, store all of them, and then calculate the average, the highest value, and how many numbers were above the average. Creating twenty separate variables (`num1`, `num2`, ..., `num20`) would be unmanageable. This is the exact problem lists are designed to solve.

## 1. What a list is

A list stores an ordered collection of values inside a single variable. You create a list with square brackets `[]` and separate its elements with commas.

```python
numbers = [1, 2, 3, 4, 5]
names = ["Ada", "Grace", "Alan"]
mixed = [1, "two", 3.0, True]
empty = []
```

A list can hold any data type, and it can even mix types in the same list, though in practice most lists hold items of the same kind. An empty list `[]` is completely valid and very common when you plan to fill it up inside a loop.

You have actually already encountered lists earlier in the course without calling them by name. Calling `.split()` on a string returns a list of words, and checking `answer in ["yes", "y"]` from Unit 03 checks membership in a list.

### Indexing

Because lists are ordered sequences just like strings, you access individual items by their **index** (position) using square brackets, starting from `0`.

```python
names = ["Ada", "Grace", "Alan"]

print(names[0])      # Ada
print(names[2])      # Alan
print(names[-1])     # Alan (counting from the end)
print(len(names))    # 3
```

Because indexing starts at `0`, a list of length `3` has valid indices `0`, `1`, and `2`. Trying to access `names[3]` raises an `IndexError`. Negative indices count backwards from the end, so `-1` is always the last item, `-2` is the second to last, and so on.

### Mutability: how lists differ from strings

In Unit 02, you saw that trying to overwrite a single character in a string fails with a `TypeError`:

```python
word = "Ada"
word[0] = "K"        # TypeError: 'str' object does not support item assignment
```

Strings are **immutable**, which means once a string is created, its contents cannot be changed. Lists, on the other hand, are **mutable**. You can replace an element at any valid index directly:

```python
names = ["Ada", "Grace", "Alan"]
names[0] = "Katherine"

print(names)         # ['Katherine', 'Grace', 'Alan']
```

This distinction between mutable and immutable types shows up everywhere in Python, especially when you start using list methods and copying lists.

## 2. Slicing in detail

Indexing grabs one element at a time. **Slicing** lets you extract a whole portion of a list as a brand-new list. Everything you learn here about slicing also works identically on strings.

### The full syntax

A slice has up to three parts separated by colons:

```python
items[start:stop:step]
```

- `start` is the index where the slice begins.
- `stop` is the index where the slice ends.
- `step` is how many indices Python jumps each time to get the next element.

All three parts are optional. When you leave `step` out, it defaults to `1` and you can drop the second colon, writing just `items[start:stop]`.

### Inclusivity and exclusivity

The single most important rule in Python slicing is that `start` is **inclusive** and `stop` is **exclusive**. That means Python includes the element at `start`, and stops right **before** reaching `stop`, so the element at `stop` is never included.

To see this clearly, picture the list `letters = ["a", "b", "c", "d", "e", "f"]` with both its positive and negative indices lined up underneath each element:

| Element | `"a"` | `"b"` | `"c"` | `"d"` | `"e"` | `"f"` |
| --- | --- | --- | --- | --- | --- | --- |
| Positive index | `0` | `1` | `2` | `3` | `4` | `5` |
| Negative index | `-6` | `-5` | `-4` | `-3` | `-2` | `-1` |

Now trace a few basic slices on `letters`:

```python
letters = ["a", "b", "c", "d", "e", "f"]

print(letters[1:4])    # ['b', 'c', 'd']  (indices 1, 2, 3 — stops before 4)
print(letters[0:3])    # ['a', 'b', 'c']  (indices 0, 1, 2)
print(letters[:3])     # ['a', 'b', 'c']  (omitting start begins at index 0)
print(letters[3:])     # ['d', 'e', 'f']  (omitting stop goes to the very end)
print(letters[:])      # ['a', 'b', 'c', 'd', 'e', 'f']  (a fresh copy of the whole list)
```

This half-open design (inclusive start, exclusive stop) feels slightly strange at first, but it has two very convenient properties:

1. With a default step of `1`, the length of `letters[start:stop]` is always `stop - start`. For example, `letters[1:4]` has `4 - 1 = 3` items.
2. Splitting a list at any index `k` with `letters[:k]` and `letters[k:]` divides it cleanly into two pieces with no overlap and no missing element. Here, `letters[:3]` gives `['a', 'b', 'c']` and `letters[3:]` gives `['d', 'e', 'f']`.

Unlike single-element indexing, slicing is forgiving about out-of-range bounds. Asking for `letters[2:100]` does not raise an `IndexError` — Python simply stops at the end of the list and returns `['c', 'd', 'e', 'f']`. Asking for an empty or impossible range like `letters[3:3]` or `letters[4:2]` returns an empty list `[]`.

### Using a positive step

Adding a third value (`step`) lets you skip elements instead of taking every consecutive one.

```python
letters = ["a", "b", "c", "d", "e", "f"]

print(letters[::2])      # ['a', 'c', 'e']  (indices 0, 2, 4)
print(letters[1::2])     # ['b', 'd', 'f']  (indices 1, 3, 5)
print(letters[1:5:2])    # ['b', 'd']       (starts at 1, jumps to 3, stops before 5)
```

Notice that `letters[::2]` leaves both `start` and `stop` blank, keeping both colons so Python knows `2` is the `step` rather than `start` or `stop`.

### Negative indices in slicing

You can use negative indices for `start`, `stop`, or both, using the negative row from the table above. When `step` is positive (including the default `1`), Python still moves **left to right**, even when the indices are negative.

```python
letters = ["a", "b", "c", "d", "e", "f"]

print(letters[-3:])      # ['d', 'e', 'f']       (the last three items)
print(letters[:-2])      # ['a', 'b', 'c', 'd']  (everything except the last two)
print(letters[-4:-1])    # ['c', 'd', 'e']       (from -4 inclusive up to -1 exclusive)
print(letters[1:-1])     # ['b', 'c', 'd', 'e']  (drop the first and last items)
```

Look closely at `letters[-4:-1]`: index `-4` is `"c"` (included), and index `-1` is `"f"` (excluded), so walking left to right gives `['c', 'd', 'e']`. You can also freely mix positive and negative indices, as in `letters[1:-1]`.

### Negative steps (negative slicing)

When `step` is negative (such as `-1` or `-2`), Python changes direction and walks **right to left**, moving backwards through the list.

Two things immediately follow from walking backwards:

1. **`start` must be to the right of `stop`** if you want any elements. If you write `letters[1:4:-1]`, Python starts at index `1` (`"b"`) and tries to walk backwards toward index `4` (`"e"`), which is already behind it in the wrong direction, so it returns `[]`.
2. **The inclusivity rule is still the same**: `start` is included and `stop` is excluded, just in the backwards direction.

Trace these examples against the index table:

```python
letters = ["a", "b", "c", "d", "e", "f"]

print(letters[4:1:-1])    # ['e', 'd', 'c']        (indices 4, 3, 2 — stops before 1)
print(letters[4:0:-1])    # ['e', 'd', 'c', 'b']   (indices 4, 3, 2, 1 — stops before 0!)
print(letters[4::-1])     # ['e', 'd', 'c', 'b', 'a']  (omitting stop includes index 0)
print(letters[-1:-4:-1])  # ['f', 'e', 'd']        (indices -1, -2, -3 — stops before -4)
print(letters[5:0:-2])    # ['f', 'd', 'b']        (indices 5, 3, 1)
```

Pay special attention to the difference between `letters[4:0:-1]` and `letters[4::-1]`. Because `stop` is always exclusive, `letters[4:0:-1]` stops right before index `0` and leaves `"a"` out. You might be tempted to write `letters[4:-1:-1]` to reach past `0`, but `-1` means the *last* element (`"f"`), not "before `0`", so `letters[4:-1:-1]` gives `[]`. Whenever you want a backwards slice to include index `0`, omit `stop` completely.

When `step` is negative, the default values for omitted bounds flip to match the backwards direction:

- Omitting `start` begins at the **last** item of the list.
- Omitting `stop` continues all the way past index `0`, so the very first item is included.

### Reversing a list with negative slicing

Putting those flipped defaults together gives one of the most common idioms in Python:

```python
letters = ["a", "b", "c", "d", "e", "f"]

reversed_letters = letters[::-1]
print(reversed_letters)   # ['f', 'e', 'd', 'c', 'b', 'a']
print(letters)            # ['a', 'b', 'c', 'd', 'e', 'f']  (original is untouched)
```

Here, `start` is omitted (so Python starts at the last element), `stop` is omitted (so Python goes all the way through index `0`), and `step` is `-1` (so Python moves backwards one item at a time). Using `-2` instead gives every second item in reverse:

```python
print(letters[::-2])      # ['f', 'd', 'b']
```

Because slicing always returns a **new** list, `letters[::-1]` leaves the original `letters` list completely unchanged. That also works on strings, so `"Python"[::-1]` produces `"nohtyP"`.

## 3. List methods

Lists come with a set of built-in methods for adding, removing, reordering, and inspecting elements.

### Adding elements

```python
names = ["Ada", "Grace"]

names.append("Alan")            # adds one item to the end
print(names)                    # ['Ada', 'Grace', 'Alan']

names.insert(0, "Katherine")    # inserts an item at index 0
print(names)                    # ['Katherine', 'Ada', 'Grace', 'Alan']
```

You will use `append()` constantly. Notice that `append()` adds its argument as a single element, so `names.append("Alan")` adds the string `"Alan"`, whereas `names.append(["Alan"])` would add a list inside your list: `['Ada', 'Grace', ['Alan']]`.

### Removing elements

```python
names = ["Ada", "Grace", "Alan"]

names.remove("Grace")           # removes the first matching value
print(names)                    # ['Ada', 'Alan']

last = names.pop()              # removes and returns the last item
print(last)                     # Alan
print(names)                    # ['Ada']

names = ["Ada", "Grace", "Alan"]
first = names.pop(0)            # removes and returns the item at index 0
print(first)                    # Ada
print(names)                    # ['Grace', 'Alan']
```

Keep the difference between these two clear: `remove()` searches by **value** and returns `None`, while `pop()` removes by **index** (defaulting to the last item if you pass no argument) and returns the removed item so you can store or print it.

### In-place modification vs. returning a new value

In Unit 02, calling `name.upper()` did not change `name` at all because strings are immutable; string methods return a new string, so you had to write `name = name.upper()`.

Most list methods do the opposite. Because lists are mutable, methods like `append()`, `insert()`, `remove()`, `sort()`, and `reverse()` modify the list **in place** and return `None`.

```python
names = ["Ada", "Grace"]
names.append("Alan")
print(names)                    # ['Ada', 'Grace', 'Alan']
```

This difference leads to a very common bug when you carry the string habit over to lists:

```python
names = ["Ada", "Grace"]
names = names.append("Alan")    # append() returns None, overwriting names!
print(names)                    # None
print(len(names))               # TypeError: object of type 'NoneType' has no len()
```

Because `append()` already modified the list and returned `None`, assigning its return value back to `names` throws away your list and replaces it with `None`. As a general rule of thumb in Python, methods whose names sound like commands (`append`, `insert`, `remove`, `sort`, `reverse`) usually modify the object in place and return `None`, while methods or functions whose names sound like descriptions (`upper`, `strip`, `split`, `sorted`) return a new value and leave the original alone.

### Sorting and reversing

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

numbers.sort()
print(numbers)                  # [1, 1, 2, 3, 4, 5, 6, 9]

numbers.sort(reverse=True)
print(numbers)                  # [9, 6, 5, 4, 3, 2, 1, 1]

shuffled = [3, 1, 4, 1, 5]
shuffled.reverse()
print(shuffled)                 # [5, 1, 4, 1, 3]
```

Be careful not to confuse `reverse()` with `sort(reverse=True)`. Calling `reverse()` simply flips the current order of the list without sorting it, while `sort(reverse=True)` sorts the elements in descending order.

If you want a sorted copy without modifying the original list, use the built-in `sorted()` function instead of the `.sort()` method:

```python
numbers = [3, 1, 4]
print(sorted(numbers))          # [1, 3, 4]
print(numbers)                  # [3, 1, 4]  (untouched)
```

Similarly, if you want a reversed copy without modifying the original list, use slicing (`numbers[::-1]`) instead of `numbers.reverse()`.

### Inspecting a list

Python provides several built-in functions and methods for checking a list's contents:

```python
numbers = [3, 1, 4, 1, 5]

print(len(numbers))             # 5
print(3 in numbers)             # True
print(10 in numbers)            # False
print(numbers.count(1))         # 2
print(numbers.index(4))         # 2 (index of the first 4)
print(sum(numbers))             # 14
print(min(numbers))             # 1
print(max(numbers))             # 5
```

Functions like `sum()`, `min()`, and `max()` save you from writing simple accumulator loops when all you need is a total or an extreme value. Writing loops manually still matters, though, because many real problems require custom conditions or extra work on each element.

Notice also that `numbers.index(99)` raises a `ValueError` (the value does not exist in the list), whereas `numbers[99]` raises an `IndexError` (the index is out of range). The names are similar, so it helps to remember which one means "bad position" and which means "missing value."

## 4. Iteration with loops and lists

Lists become genuinely powerful when you combine them with `for` loops. You can iterate directly over the elements of a list without using `range()` or indices:

```python
names = ["Ada", "Grace", "Alan"]

for name in names:
    print(f"Hello, {name}!")
```

On each iteration, `name` takes the next item in `names`. You can also iterate by index using `range(len(names))`:

```python
for i in range(len(names)):
    print(f"{i}: {names[i]}")
```

Prefer direct iteration (`for name in names:`) by default. It is cleaner, easier to read, and less prone to off-by-one errors. Only reach for `range(len(...))` when you actually need the index itself. (Later in Unit 10, you will also meet `enumerate()`, which gives you both the index and the item cleanly.)

### Building a list in a loop

This is the list version of the accumulator pattern from Unit 04. Start with an empty list, append new values inside the loop, and use the finished list afterwards:

```python
squares = []

for number in range(1, 6):
    squares.append(number ** 2)

print(squares)                  # [1, 4, 9, 16, 25]
```

### Filtering

You can build a new list containing only the items that pass a condition:

```python
numbers = [4, 7, 2, 9, 4, 1, 8]

evens = []
for number in numbers:
    if number % 2 == 0:
        evens.append(number)

print(evens)                    # [4, 2, 4, 8]
```

### Transforming

You can also build a new list by applying an operation to every item in an existing list:

```python
names = ["ada", "grace", "alan"]

loud = []
for name in names:
    loud.append(name.upper())

print(loud)                     # ['ADA', 'GRACE', 'ALAN']
```

In real Python codebases, you will often see transforming and filtering written in a compact one-line syntax called a **list comprehension**:

```python
loud = [name.upper() for name in names]
```

It is worth recognizing list comprehensions when you see them online, but stick to writing out full `for` loops for now. Once the loop patterns feel automatic, picking up list comprehensions takes only a few minutes.

## 5. Common traps

[`list_traps.py`](/code/06-lists/list_traps.py) contains small broken examples of these mistakes so you can uncomment and debug them one at a time.

### Modifying a list while iterating over it

Removing items from a list while a `for` loop is iterating over that same list causes elements to be skipped, because every deletion shifts the remaining items' indices underneath the loop. Instead, either build a new list with the items you want to keep, or iterate over a copy created with slicing (`for n in numbers[:]:`).

### Aliasing: two variables referencing the same list

Predict what this prints before running it:

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)                        # [1, 2, 3, 4]
```

Assigning `b = a` does **not** copy the list. It gives the exact same list object a second variable name (an **alias**). Because both `a` and `b` point to the same list in memory, mutating the list through `b` is immediately visible through `a`.

If you want an independent copy, create one explicitly:

```python
b = a[:]                        # slice the whole list
b = list(a)                     # or pass it to list()
```

### Off-by-one at the end

```python
names = ["Ada", "Grace", "Alan"]
print(names[len(names)])        # IndexError
```

Because indices start at `0`, the last valid index is `len(names) - 1`, never `len(names)`. To get the last element cleanly, use `names[-1]`.

## 6. Lists of lists

Because a list can hold any type of value, its elements can be other lists. This is useful for grids, tables, or grouped pairs of data:

```python
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(grid[0])                  # [1, 2, 3]
print(grid[0][0])               # 1
print(grid[2][1])               # 8
```

Read `grid[2][1]` from left to right: `grid[2]` retrieves the inner list `[7, 8, 9]`, and `[1]` retrieves index `1` from that inner list, which is `8`. You can iterate over every cell with a nested loop:

```python
for row in grid:
    for value in row:
        print(value, end=" ")
    print()
```

## 7. Putting it together

Here is a small shopping list program that combines `while True`, `break`, `.strip()`, `append()`, and iteration:

```python
shopping = []

while True:
    item = input("Item (or 'done' to finish): ").strip()

    if item.lower() == "done":
        break

    if item:
        shopping.append(item)

print()
print(f"Your list has {len(shopping)} items:")
for item in shopping:
    print(f"  - {item}")
```

Once you have this running, try extending it on your own:

- Print the items in alphabetical order using `sorted()`, without losing the original order.
- Ask for a price alongside each item, store the prices in a second list, and print the total cost. (You will probably notice that keeping two separate lists synchronized by index feels clumsy; Unit 08 introduces dictionaries, which solve that much more cleanly.)
- Let the user remove an item by name before printing the final list.

When you feel comfortable with these ideas, move on to the [Unit 06 Exercises](/06-lists/exercises/).

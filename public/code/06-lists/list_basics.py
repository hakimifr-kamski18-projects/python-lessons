# Unit 06 - list basics and slicing
# Run this with the Run button in your editor.
# Predict each line before running it.

numbers = [1, 2, 3, 4, 5]
names = ["Ada", "Grace", "Alan"]
mixed = [1, "two", 3.0, True]
empty = []

print(numbers)
print(names)
print(mixed)
print(empty)

print()

# Lists you have already seen earlier in the course:
print("a,b,c".split(","))       # returns a list
print("yes" in ["yes", "y"])    # membership check against a list

print()

# ---------------------------------------------------------------
# Indexing (positions start at 0)

print(names[0])      # Ada
print(names[2])      # Alan
print(names[-1])     # Alan (last item)
print(len(names))    # 3

# Uncomment to see the IndexError:
# print(names[3])

print()

# ---------------------------------------------------------------
# Mutability: strings are immutable, lists are mutable

word = "Ada"
# word[0] = "K"      # TypeError: strings cannot be modified in place

names = ["Ada", "Grace", "Alan"]
names[0] = "Katherine"
print(names)         # ['Katherine', 'Grace', 'Alan']

print()

# ---------------------------------------------------------------
# Slicing: items[start:stop:step]
# start is inclusive, stop is exclusive

letters = ["a", "b", "c", "d", "e", "f"]

print(letters[1:4])      # ['b', 'c', 'd']
print(letters[:3])       # ['a', 'b', 'c']
print(letters[3:])       # ['d', 'e', 'f']
print(letters[:])        # ['a', 'b', 'c', 'd', 'e', 'f'] (copy)
print(letters[::2])      # ['a', 'c', 'e']

# Negative indices (still left-to-right with default step +1)
print(letters[-3:])      # ['d', 'e', 'f']
print(letters[:-2])      # ['a', 'b', 'c', 'd']
print(letters[-4:-1])    # ['c', 'd', 'e']

# Negative steps (walks right-to-left)
print(letters[4:1:-1])   # ['e', 'd', 'c']
print(letters[4:0:-1])   # ['e', 'd', 'c', 'b'] (index 0 excluded)
print(letters[4::-1])    # ['e', 'd', 'c', 'b', 'a'] (index 0 included)
print(letters[1:4:-1])   # [] (wrong direction)

# Reversing a list with negative slicing (returns a new list)
print(letters[::-1])     # ['f', 'e', 'd', 'c', 'b', 'a']
print(letters[::-2])     # ['f', 'd', 'b']
print(letters)           # original list is untouched

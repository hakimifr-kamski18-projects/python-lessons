# Unit 06 - list slicing
# Predict each print statement before running the file.

letters = ["a", "b", "c", "d", "e", "f"]
# Positive index:   0    1    2    3    4    5
# Negative index:  -6   -5   -4   -3   -2   -1

# Basic slicing: start is inclusive, stop is exclusive
print(letters[1:4])      # ['b', 'c', 'd']
print(letters[0:3])      # ['a', 'b', 'c']

# Omitting start, stop, or both
print(letters[:3])       # ['a', 'b', 'c']
print(letters[3:])       # ['d', 'e', 'f']
print(letters[:])        # ['a', 'b', 'c', 'd', 'e', 'f'] (a shallow copy)

# Out-of-bounds slice indices do not raise IndexError
print(letters[2:100])    # ['c', 'd', 'e', 'f']

# Using a step: [start:stop:step]
print(letters[::2])      # ['a', 'c', 'e']
print(letters[1::2])     # ['b', 'd', 'f']
print(letters[1:5:2])    # ['b', 'd']

# Negative indices in slices
print(letters[-3:])      # ['d', 'e', 'f']  (last 3 items)
print(letters[:-1])      # ['a', 'b', 'c', 'd', 'e']  (everything except the last)
print(letters[-5:-2])    # ['b', 'c', 'd']

# Negative step: moving right to left
print(letters[4:1:-1])   # ['e', 'd', 'c']
print(letters[1:4:-1])   # []  (start is left of stop, so nothing is collected)

# Reversing the whole list with a negative step
print(letters[::-1])     # ['f', 'e', 'd', 'c', 'b', 'a']
print(letters[::-2])     # ['f', 'd', 'b']
print(letters)           # original list is untouched

---
title: Unit 03 solutions
sidebar:
  label: Solutions
  order: 3
---

## Warm-ups

### 3.1 Predict the boolean

```python
10 > 5              # True
10 > 10             # False (strictly greater)
10 >= 10            # True
"a" == "A"          # False (case matters)
"a" != "A"          # True
3 * 2 == 6          # True (multiplication happens before comparison)
not (5 > 3)         # False (not True is False)
5 > 3 and 2 > 4     # False (one side is False)
5 > 3 or 2 > 4      # True (at least one side is True)
```

Notice `3 * 2 == 6`: Python evaluates arithmetic operators before comparison operators (operator precedence), so it computes `6 == 6`, which is `True`. Whenever you are unsure about precedence, parentheses make the grouping explicit.

### 3.2 Spot the bug

```python
if age >= 17 or age < 17:
```

Every number is either greater than or equal to 17 or less than 17, so one side of the `or` is always `True` and the condition never fails. If you substitute `15` for `age`, `15 >= 17` is `False` while `15 < 17` is `True`, making the whole `or` expression `True`.

Keep only the check you actually want and use `else` for the other case:

```python
age = int(input("Age: "))

if age >= 17:
    print("Can drive")
else:
    print("Cannot drive")
```

### 3.3 Spot the second bug

```python
if number > 1 or number < 10:
```

Using `or` here means a number passes as long as it satisfies either side, and `50` satisfies `50 > 1`. You need **both** conditions to hold at the same time, so replace `or` with `and`:

```python
number = int(input("Number: "))

if number > 1 and number < 10:
    print("Between 1 and 10")
```

You can also write this as a chained comparison:

```python
if 1 < number < 10:
    print("Between 1 and 10")
```

Because 1 and 10 are excluded, strict `<` and `>` are right here. If the endpoints needed to be included, you would use `<=` and `>=`.

### 3.4 Branch order

In the original code, `95 > 60` is `True`, so the first branch matches immediately and prints `"C"`, making `elif score > 90:` unreachable. Put the stricter condition first:

```python
score = 95

if score > 90:
    print("A")
elif score > 60:
    print("C")
else:
    print("F")
```

Notice a subtle boundary detail in the original snippet too: because it uses `>` instead of `>=`, a score of exactly `60` gets `"F"` and `90` gets `"C"`. Always check whether boundaries should be inclusive (`>=`) or exclusive (`>`).

---

## Core

### 3.5 Even or odd

```python
number = int(input("Number: "))

if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
```

If dividing by 2 leaves a remainder of `0`, the number is even. This also handles `0` (`0 % 2 == 0`, so even) and negative numbers (`-3 % 2 == 1`, so odd).

### 3.6 Biggest of three

```python
a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))

if a >= b and a >= c:
    biggest = a
elif b >= a and b >= c:
    biggest = b
else:
    biggest = c

print(f"The biggest is {biggest}")
```

Using `>=` instead of `>` is essential for ties. If you used strict `>` and entered `5, 5, 1`, neither of the first two branches would match, so execution would fall into `else` and wrongly report `1`.

Another common mistake is writing `if a > b and b > c`, which only catches inputs that are already sorted in descending order and fails on inputs like `3, 1, 2`. In real code you would simply call `max(a, b, c)`, but writing the comparisons by hand is great practice for compound conditions.

### 3.7 Cinema tickets

```python
age = int(input("Age: "))

if age < 5:
    price = 0
elif age < 18:
    price = 8
elif age < 65:
    price = 14
else:
    price = 9

print(f"Ticket price: {price} dollars")
```

Because `elif` branches are evaluated in order, `age < 18` only runs when `age < 5` was already `False` (meaning `age >= 5`). Writing the explicit range `5 <= age < 18` is also completely valid if you prefer it.

Check all six boundaries to make sure there are no off-by-one errors between `<` and `<=`:

- `4` -> `0`
- `5` -> `8`
- `17` -> `8`
- `18` -> `14`
- `64` -> `14`
- `65` -> `9`

### 3.8 Password check

```python
password = input("Password: ")
length = len(password)

if length >= 12:
    print("Strong")
elif length >= 8:
    print("Acceptable")
else:
    print("Weak")
```

Notice that we did **not** call `.strip()` on `password`. In a real login system, spaces are valid password characters, so stripping whitespace would silently alter what the user entered. Calling `.strip()` on user input is a helpful habit for names and menu choices, not a universal rule.

### 3.9 Login

```python
correct_user = "ada"
correct_pass = "secret123"

username = input("Username: ").strip().lower()
password = input("Password: ")

if username != correct_user:
    print("No such user")
elif password != correct_pass:
    print("Wrong password")
else:
    print("Welcome")
```

Checking `username` first ensures that if both the username and password are wrong, the user sees `"No such user"` rather than `"Wrong password"`. (Real-world systems usually show one generic error message for both cases so an attacker cannot tell which usernames exist, though this exercise asks for separate messages to practice branching.)

You can also write the same logic with a nested `if`:

```python
if username == correct_user:
    if password == correct_pass:
        print("Welcome")
    else:
        print("Wrong password")
else:
    print("No such user")
```

### 3.10 Triangle or not

```python
a = float(input("Side 1: "))
b = float(input("Side 2: "))
c = float(input("Side 3: "))

if a + b > c and a + c > b and b + c > a:
    print("That is a triangle")
else:
    print("That is not a triangle")
```

All three inequalities must hold at once, so every connector must be `and` (using `or` would accept almost any triple of numbers). Using strict `>` rather than `>=` properly rejects `1, 2, 3`, where the two shorter sides lie flat along the longest side instead of forming a triangle.

### 3.11 BMI category

```python
weight = float(input("Weight in kg: "))
height = float(input("Height in metres: "))

bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"

print(f"Your BMI is {bmi:.1f}, which is {category}")
```

Because `**` has higher precedence than `/`, `weight / height ** 2` gives the same result as `weight / (height ** 2)`, though keeping the parentheses makes the formula easier to read at a glance. Testing with a known pair like 70 kg and 1.75 m gives roughly `22.9` (normal), which quickly catches mistakes like `(weight / height) ** 2`.

### 3.12 Yes or no, properly

```python
answer = input("Do you agree? ").strip().lower()

if answer in ["y", "yes"]:
    print("You agreed")
elif answer in ["n", "no"]:
    print("You disagreed")
else:
    print("I did not understand")
```

Calling `.strip().lower()` handles capitalization and accidental spaces in one step, and `in ["y", "yes"]` checks both spellings without falling into the `or` trap. Writing `if answer == "y" or answer == "yes":` is equally correct. Including the `else` branch ensures unexpected input like `"ya"` is caught explicitly instead of silently treated as no.

---

## Stretch

### 3.13 Leap year

```python
year = int(input("Year: "))

if year % 400 == 0:
    is_leap = True
elif year % 100 == 0:
    is_leap = False
elif year % 4 == 0:
    is_leap = True
else:
    is_leap = False

if is_leap:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
```

Putting the most specific rule (`year % 400 == 0`) first encodes the priority cleanly: `2000` matches the first branch (`True`), `1900` skips the first and matches `year % 100 == 0` (`False`), and `2024` falls through to `year % 4 == 0` (`True`).

You can also express the exact same rule as a single boolean expression:

```python
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    is_leap = True
else:
    is_leap = False
```

Both versions pass all five test cases (`2024` yes, `2023` no, `1900` no, `2000` yes, `2100` no), and comparing them shows how a top-to-bottom `elif` chain is often easier to read than one dense compound condition.

### 3.14 Income tax

```python
income = float(input("Annual income: "))

if income <= 10000:
    tax = 0
elif income <= 30000:
    tax = (income - 10000) * 0.20
else:
    tax_from_lower_brackets = 20000 * 0.20
    tax = tax_from_lower_brackets + (income - 30000) * 0.40

print(f"Tax on {income:.2f} is {tax:.2f}")
```

In a progressive bracket calculation, anyone in the top bracket still pays the full tax from every bracket below it (`20000 * 0.20 = 4000`), plus 40 percent of the portion above `30000`. A common bug is writing `tax = (income - 30000) * 0.40` in the `else` branch, which drops the `4000` from the middle bracket and gives `8000` instead of `12000` for an income of `50000`.

Check the test values:

- `5000` -> `0.00`
- `10000` -> `0.00`
- `30000` -> `4000.00`
- `50000` -> `12000.00`

### 3.15 Rock paper scissors

```python
p1 = input("Player 1: ").strip().lower()
p2 = input("Player 2: ").strip().lower()

if p1 == p2:
    print("Draw")
elif (
    (p1 == "rock" and p2 == "scissors")
    or (p1 == "scissors" and p2 == "paper")
    or (p1 == "paper" and p2 == "rock")
):
    print("Player 1 wins")
else:
    print("Player 2 wins")
```

Wrapping the `elif` condition in outer parentheses lets you split it cleanly across multiple lines without needing trailing backslashes (`\`).

Instead of listing all nine combinations (`3 x 3`), this solution handles every case in just three branches: check for a draw first, check the three combinations where player 1 wins, and let everything else fall through to `else`.

As a preview of Unit 06 (lists), you can also validate moves and even compute the winner with modular arithmetic using `.index()`:

```python
moves = ["rock", "paper", "scissors"]

if p1 not in moves or p2 not in moves:
    print("Invalid move")
elif p1 == p2:
    print("Draw")
elif (moves.index(p1) - moves.index(p2)) % 3 == 1:
    print("Player 1 wins")
else:
    print("Player 2 wins")
```

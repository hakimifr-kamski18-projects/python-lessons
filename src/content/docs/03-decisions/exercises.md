---
title: Unit 03 exercises
sidebar:
  label: Exercises
  order: 2
---

Predict the output of each snippet before you run it. Read your conditions aloud as sentences, saying `==` as "is equal to" and `=` as "gets", and remember that in an `if`/`elif`/`else` chain only the first matching branch runs.

---

## Warm-ups

### 3.1 Predict the boolean

Write down `True` or `False` for each expression, then check your answers in the Python console.

```python
10 > 5
10 > 10
10 >= 10
"a" == "A"
"a" != "A"
3 * 2 == 6
not (5 > 3)
5 > 3 and 2 > 4
5 > 3 or 2 > 4
```

### 3.2 Spot the bug

This program is meant to check whether someone is old enough to drive in a country where the minimum age is 17, but it prints `"Can drive"` for everyone, even a 15-year-old.

```python
age = int(input("Age: "))

if age >= 17 or age < 17:
    print("Can drive")
```

Explain in your own words why it always prints `"Can drive"`, and fix it.

### 3.3 Spot the second bug

This program is meant to check whether a number is strictly between 1 and 10 (meaning 1 and 10 are not included), yet it says yes for 50.

```python
number = int(input("Number: "))

if number > 1 or number < 10:
    print("Between 1 and 10")
```

Explain why it fails and fix it.

### 3.4 Branch order

This snippet is meant to grade a test, but it gives a score of 95 a C. Fix it.

```python
score = 95

if score > 60:
    print("C")
elif score > 90:
    print("A")
else:
    print("F")
```

---

## Core

### 3.5 Even or odd

Ask the user for a whole number and print whether it is even or odd. Use the modulo operator (`%`) that you saw in Unit 01.

### 3.6 Biggest of three

Ask for three numbers and print the biggest one using comparisons rather than `max()`.

Test your program with all six orderings of the same three numbers (for example `1, 2, 3`, `1, 3, 2`, `2, 1, 3`, `2, 3, 1`, `3, 1, 2`, and `3, 2, 1`), as well as a tie such as `5, 5, 1`. Every ordering should give the right answer.

### 3.7 Cinema tickets

A cinema sets ticket prices by age (all ages are whole numbers):

- Under 5: free
- 5 to 17: 8 dollars
- 18 to 64: 14 dollars
- 65 and over: 9 dollars

Ask for an age and print the price. Test every boundary value where the price changes (`4`, `5`, `17`, `18`, `64`, and `65`). Testing boundaries is a great habit to build early.

### 3.8 Password check

Ask for a password and print whether it is `Strong`, `Acceptable`, or `Weak` using these rules:

- Strong: at least 12 characters
- Acceptable: at least 8 characters
- Weak: anything shorter

Use `len()` to measure the length.

### 3.9 Login

Store a username and password in variables at the top of the file, then ask the user for both. Print `"Welcome"` if both match, `"Wrong password"` if only the username matches, and `"No such user"` if the username does not match.

### 3.10 Triangle or not

Ask for three side lengths and print whether they can form a triangle. The geometric rule is that the sum of any two sides must be strictly greater than the third side.

Sides `3`, `4`, and `5` form a valid triangle. Sides `1`, `2`, and `10` do not, and neither do `1`, `2`, and `3` (which collapse into a flat line).

### 3.11 BMI category

Ask for a weight in kilograms and a height in metres. Calculate the BMI (weight divided by height squared), print the BMI rounded to one decimal place, and print the category:

- Under 18.5: underweight
- 18.5 up to, but not including, 25: normal
- 25 up to, but not including, 30: overweight
- 30 and over: obese

### 3.12 Yes or no, properly

Ask a yes-or-no question. Accept `y`, `yes`, `Y`, `YES`, and `" yes "` as yes, and the matching variations (`n`, `no`, and so on) as no. For anything else, print `"I did not understand"`. (In Unit 04 you will learn how to keep asking until the user gives a valid answer.)

This is Exercise 2.4 done properly, and it is a classic place to fall into the `or` trap from the lesson. Use `if answer in ["y", "yes"]:` to check multiple valid spellings cleanly.

---

## Stretch

### 3.13 Leap year

Ask for a year and print whether it is a leap year. The rules are:

- If it is divisible by 4, it is a leap year.
- Unless it is also divisible by 100, in which case it is not a leap year.
- Unless it is also divisible by 400, in which case it is a leap year after all.

For example, 2024 is a leap year, 1900 is not, and 2000 is. Take your time with this one and test 2024, 2023, 1900, 2000, and 2100.

### 3.14 Income tax

Ask for an annual income and calculate the tax using these progressive brackets:

- The first 10,000 is tax-free.
- The next 20,000 (from 10,000 up to 30,000) is taxed at 20 percent.
- Anything above 30,000 is taxed at 40 percent.

For example, an income of 50,000 pays 0 on the first 10,000, 20 percent of 20,000 (4,000) on the middle bracket, and 40 percent of the remaining 20,000 (8,000) on the top bracket, for a total tax of 12,000.

Work out the arithmetic on paper first, then test with 5000, 10000, 30000, and 50000 to verify that the boundaries and lower brackets add up properly.

### 3.15 Rock paper scissors

Ask two players for their choices, player 1 first and player 2 second, then print who wins or whether it is a draw. Rock beats scissors, scissors beats paper, and paper beats rock.

After you get it working, count how many branches (`if`, `elif`, and `else`) you used and think about whether you could use fewer. Handling a draw first and then checking only the three cases where player 1 wins is much shorter than writing out all nine combinations.

---

## Check yourself

Try to do these without looking at your notes:

- Write an `if`/`elif`/`else` chain from a blank file.
- Explain the difference between `=` and `==`.
- Explain why `if answer == "yes" or "y":` is always true.
- Test whether a number is within a range using a chained comparison like `0 <= x <= 10`.

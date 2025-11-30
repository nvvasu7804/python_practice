# ---------------------------------------------
# 📌 Numbers in Python – Integers (Basic Math)
# ---------------------------------------------

# Numbers are used everywhere in programming:
# - scores in games
# - calculations
# - data analysis
# - storing numeric information
# Python handles numbers differently based on how we use them.

# Here we begin with INTEGERS (whole numbers like 1, 20, -5, 100).


# --------------------------------------------------------------
# 👉 Basic Arithmetic with Integers (+, -, *, /)
# --------------------------------------------------------------

print(5 + 7)    # Addition → 12
print(10 - 3)   # Subtraction → 7
print(4 * 6)    # Multiplication → 24
print(9 / 3)    # Division → 3.0  (division always gives a float)


# --------------------------------------------------------------
# 👉 Exponents (powers) using **
# --------------------------------------------------------------

print(2 ** 3)   # 2 to the power of 3 → 8
print(5 ** 2)   # 5 squared → 25
print(10 ** 4)  # 10,000 (10 raised to 4)


# --------------------------------------------------------------
# 👉 Order of Operations (BODMAS / PEMDAS)
# --------------------------------------------------------------

print(3 + 2 * 5)     # Multiplication happens first → 13
print((3 + 2) * 5)   # Parentheses first → 25


# --------------------------------------------------------------
# 👉 Spaces don't matter in math expressions
# --------------------------------------------------------------

print(4+6 -2)    # Same output → 8
print(4 + 6 - 2) # Same output → 8


# --------------------------------------------------------------
# 📝 Note:
# Integers do not have quotes. If you use quotes, it becomes a string:
#
# "5"  → string
# 5    → integer
# --------------------------------------------------------------


# -------------------------------------------------------
# 📌 Floats in Python (Decimal Numbers)
# -------------------------------------------------------

# A *float* is any number that has a decimal point.
# Examples: 3.14, 0.5, -2.0, 10.75

# Python calls them "floats" because the decimal point can *float* to any position.


# -------------------------------------------------------
# 👉 Basic float operations
# -------------------------------------------------------

print(0.5 + 0.3)   # 0.8
print(1.2 + 2.3)   # 3.5
print(4.5 - 1.2)   # 3.3
print(2 * 0.5)     # 1.0
print(5 * 0.25)    # 1.25


# -------------------------------------------------------
# 👉 Float imprecision (very normal in programming)
# -------------------------------------------------------

# Sometimes Python cannot represent decimal values perfectly:
print(0.3 + 0.1)   # 0.4 (works fine)
print(0.2 + 0.1)   # 0.30000000000000004 (small extra digits)
print(3 * 0.1)     # 0.30000000000000004

# Don't worry — this happens in ALL programming languages.
# It’s due to how computers store decimal numbers in binary.


# -------------------------------------------------------
# 👉 Good news:
# In most cases, floats behave exactly as you expect.
# Only sometimes you'll see very tiny extra digits.
# -------------------------------------------------------


# ------------------------------------------------------
# 📌 Integers and Floats Together in Python
# ------------------------------------------------------

# When you divide any two numbers (even whole numbers),
# Python ALWAYS returns a float.

print(8 / 2)   # Output: 4.0 (not 4)


# ------------------------------------------------------
# 👉 Mixing integers and floats
# ------------------------------------------------------
# If ANY number in an operation is a float,
# the final answer will also be a float.

print(5 + 2.0)     # 7.0
print(3 * 4.0)     # 12.0
print(7.0 - 1)     # 6.0
print(2.0 ** 3)    # 8.0


# ------------------------------------------------------
# 👉 Why does Python do this?
# ------------------------------------------------------
# Python automatically converts results to float when a float is involved
# because floats are more "precise" and can handle decimals.


# ------------------------------------------------------
# 📝 Summary:
# - Division -> always gives a float
# - Any operation with a float -> result becomes float
# ------------------------------------------------------




# ------------------------------------------------------
# 📌 Multiple Assignment in Python
# ------------------------------------------------------

# You can assign values to several variables in ONE line.
# This makes your code shorter and cleaner.

# Format:
# variable1, variable2 = value1, value2


# ------------------------------------------------------
# 👉 Example 1: Assigning multiple numbers at once
# ------------------------------------------------------

a, b, c = 10, 20, 30

print(a)   # 10
print(b)   # 20
print(c)   # 30


# ------------------------------------------------------
# 👉 Example 2: Initializing several values at zero
# ------------------------------------------------------

x, y, z = 0, 0, 0
print(x, y, z)    # 0 0 0


# ------------------------------------------------------
# 👉 Example 3: Assigning different data types
# ------------------------------------------------------

name, age, city = "Vasu", 21, "Giddalur"

print(name)   # Vasu
print(age)    # 21
print(city)   # Giddalur


# ------------------------------------------------------
# 📝 Important rule:
# The number of variables must match the number of values!
#
# Example:
# a, b = 1, 2     → ✔️ works
# a, b = 1, 2, 3  → ❌ error (too many values)
# ------------------------------------------------------


# ------------------------------------------------------
# 📌 Constants in Python
# ------------------------------------------------------

# A constant is a value that should NOT change while the program runs.
# Example: maximum limits, fixed sizes, tax percentages, etc.

# Python does NOT have true constants like some other languages.
# But programmers follow a RULE:
# 👉 Write the variable name in ALL CAPITAL LETTERS to show it is a constant.


# ------------------------------------------------------
# 👉 Example 1: A basic constant
# ------------------------------------------------------

MAX_USERS = 1000      # Should not change
print(MAX_USERS)


# ------------------------------------------------------
# 👉 Example 2: Using constants for fixed values
# ------------------------------------------------------

PI = 3.14159
GRAVITY = 9.81
APP_VERSION = "1.0.0"

print(PI)
print(GRAVITY)
print(APP_VERSION)


# ------------------------------------------------------
# 👉 Example 3: Constants used inside calculations
# ------------------------------------------------------

RADIUS = 5
area = PI * (RADIUS ** 2)
print("Area of circle:", area)


# ------------------------------------------------------
# Python will NOT stop you from changing a constant, but you should NOT do it.
# Constants written in CAPITAL LETTERS are meant to stay the same.
# ------------------------------------------------------

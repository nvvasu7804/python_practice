# 3-11 Intentional Error
# This program intentionally produces an IndexError, then shows the correction.

fruits = ["apple", "banana", "mango"]

print("Intentional Error Example:")
# The line below will cause an IndexError because index 3 doesn't exist.
# Uncomment it to see the error:
# print(fruits[3])   # ❌ IndexError: list index out of range

print("\nCorrected Version:")
print(fruits[2])     # ✔ Accessing a valid index

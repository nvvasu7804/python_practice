# -------------------------------------------------------
# 📌 3-8 Seeing the World
# -------------------------------------------------------
# I am creating a list of places I want to visit.
# The list should NOT be in alphabetical order so I can test sorting.

places = ["tokyo", "new york", "rome", "dubai", "bali"]

# Print original list
print("Original list:")
print(places)

# Print list in alphabetical order using sorted() (temporary)
print("\nTemporarily sorted (A-Z):")
print(sorted(places))

# Show original list still unchanged
print("\nOriginal list after sorted():")
print(places)

# Print list in reverse alphabetical order using sorted()
print("\nTemporarily sorted (Z-A):")
print(sorted(places, reverse=True))

# Show original list still unchanged
print("\nOriginal list again:")
print(places)

# Reverse list permanently
places.reverse()
print("\nList after reverse():")
print(places)

# Reverse again to restore original order
places.reverse()
print("\nList after second reverse() (original order restored):")
print(places)

# Store list alphabetically using sort()
places.sort()
print("\nList after sort() (A-Z):")
print(places)

# Store list in reverse alphabetical order
places.sort(reverse=True)
print("\nList after sort(reverse=True) (Z-A):")
print(places)

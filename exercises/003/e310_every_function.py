# -------------------------------------------------------
# 📌 3-10 Every Function
# -------------------------------------------------------
# I will store a list of my favorite foods and apply all list functions:
#   - sorted(), sort(), reverse(), append(), insert(), pop(), remove(), len()

foods = ["pizza", "burger", "pasta", "biryani", "noodles"]

# Show original list
print("Original list:")
print(foods)

# Temporary alphabetical order
print("\nTemporarily sorted list:")
print(sorted(foods))

# Temporary reverse alphabetical order
print("\nTemporarily sorted (reverse):")
print(sorted(foods, reverse=True))

# Append an item
foods.append("sandwich")
print("\nAfter append():")
print(foods)

# Insert an item at the beginning
foods.insert(0, "fries")
print("\nAfter insert() at position 0:")
print(foods)

# Remove an item by value
foods.remove("burger")
print("\nAfter remove('burger'):")
print(foods)

# Pop the last item
popped_item = foods.pop()
print("\nAfter pop():")
print(foods)
print("Popped item:", popped_item)

# Pop an item from the middle
middle_item = foods.pop(2)
print("\nAfter pop(2):")
print(foods)
print("Popped middle item:", middle_item)

# Reverse the list permanently
foods.reverse()
print("\nAfter reverse():")
print(foods)

# Sort permanently A-Z
foods.sort()
print("\nAfter sort():")
print(foods)

# Sort permanently Z-A
foods.sort(reverse=True)
print("\nAfter sort(reverse=True):")
print(foods)

# Print length of final list
print("\nNumber of items in the final list:", len(foods))

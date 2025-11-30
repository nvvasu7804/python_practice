# -------------------------------------------------------
# 📌 What Is a List in Python?
# -------------------------------------------------------

# A list is a collection of items stored in a specific order.
# You can store anything inside a list:
# - names
# - numbers
# - strings
# - mixed data
# - even other lists!

# Lists in Python are written using square brackets:  [ ]
# Items in the list are separated by commas.


# -------------------------------------------------------
# 👉 Example 1: A simple list of fruits
# -------------------------------------------------------

fruits = ["apple", "banana", "mango", "orange"]
print(fruits)

# Output will look like:
# ['apple', 'banana', 'mango', 'orange']


# -------------------------------------------------------
# 👉 Example 2: A list of numbers
# -------------------------------------------------------

scores = [10, 20, 30, 40]
print(scores)


# -------------------------------------------------------
# 👉 Example 3: A mixed list (Python allows it!)
# -------------------------------------------------------

mixed_list = ["Vasu", 21, 5.9, True]
print(mixed_list)


# -------------------------------------------------------
# Since a list usually contains more than one item,
# it’s a good practice to use PLURAL names:
# fruits, cars, scores, names, etc.
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Accessing Elements in a List
# -------------------------------------------------------

# Lists are ordered, meaning each item has a position (called an INDEX).
# Index numbers start from 0 in Python:
# First item → index 0
# Second item → index 1
# Third item → index 2
# and so on...


# -------------------------------------------------------
# 👉 Example 1: Accessing items using index
# -------------------------------------------------------

cars = ["Tesla", "BMW", "Audi", "Mercedes"]

print(cars[0])   # First element → Tesla
print(cars[1])   # Second element → BMW
print(cars[2])   # Third element → Audi
print(cars[3])   # Fourth element → Mercedes


# -------------------------------------------------------
# 👉 Example 2: Using string methods on list items
# -------------------------------------------------------

print(cars[0].upper())    # TESLA
print(cars[1].lower())    # bmw
print(cars[2].title())    # Audi


# -------------------------------------------------------
# 👉 Example 3: Accessing items inside a list of names
# -------------------------------------------------------

friends = ["vasu", "praveen", "arjun"]

print(friends[0].title())   # Vasu
print(friends[1].title())   # Praveen
print(friends[2].title())   # Arjun


# -------------------------------------------------------
# - Lists start at index 0
# - list_name[index] → returns the specific item
# - You can apply string methods to the item you access
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Index Positions Start at 0 (NOT 1)
# -------------------------------------------------------

# Python starts counting list items from index 0.
# So the positions look like this:
#
#   [ "item1",  "item2",   "item3",   "item4" ]
#      index0    index1     index2      index3
#
# This is how almost all programming languages work.

# If you get unexpected results, you might be using the wrong index
# (this mistake is called an "off-by-one error").


# -------------------------------------------------------
# 👉 Example 1: Accessing items using correct indexes
# -------------------------------------------------------

games = ["cricket", "football", "hockey", "kabaddi"]

print(games[1])   # Second item → football
print(games[3])   # Fourth item  → kabaddi


# -------------------------------------------------------
# 📌 Accessing the LAST item using negative indexes
# -------------------------------------------------------

# -1 means "last item"
# -2 means "second from last"
# -3 means "third from last", etc.

print(games[-1])   # kabaddi (last item)
print(games[-2])   # hockey  (second last)
print(games[-3])   # football
print(games[-4])   # cricket


# -------------------------------------------------------
# 📝 Why negative indexes are useful?
# -------------------------------------------------------
# You can access the last elements without knowing how long the list is.
# Very helpful when the list size changes or comes from user input.
# -------------------------------------------------------



# -------------------------------------------------------
# 📌 Using Individual Values from a List
# -------------------------------------------------------

# You can use any single value from a list just like you use a normal variable.
# For example, you can put list values inside f-strings to make sentences.


# -------------------------------------------------------
# 👉 Example 1: Using a value from a list in a sentence
# -------------------------------------------------------

movies = ["inception", "interstellar", "tenet", "memento"]

message = f"My favorite movie is {movies[1].title()}."
print(message)
# Output: My favorite movie is Interstellar.


# -------------------------------------------------------
# 👉 Example 2: Using another value from the list
# -------------------------------------------------------

fruits = ["apple", "banana", "mango"]

print(f"I ate a {fruits[2].title()} today.")  
# Output: I ate a Mango today.


# -------------------------------------------------------
# 👉 Example 3: Combining list items inside a message
# -------------------------------------------------------

players = ["virat", "rohit", "dhoni"]

info = f"The opening batsman is {players[1].title()}."
print(info)
# Output: The opening batsman is Rohit.


# -------------------------------------------------------
# Use index + .title(), .upper(), or .lower() to format your output nicely.
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Changing, Adding, and Removing Elements (Intro)
# -------------------------------------------------------

# Lists are dynamic — meaning they can grow, shrink, and change
# while your program is running.

# For example:
# - A game might remove an alien when it is shot
# - A shopping cart might add or remove items
# - A playlist might change its songs


# -------------------------------------------------------
# 📌 Modifying Elements in a List
# -------------------------------------------------------

# To change an item in a list, use:
# list_name[index] = new_value

# The index tells Python which position to change.


# -------------------------------------------------------
# 👉 Example 1: Changing the first item
# -------------------------------------------------------

colors = ["red", "blue", "green"]
print(colors)   # Before change

colors[0] = "yellow"     # Change 'red' → 'yellow'
print(colors)   # After change


# -------------------------------------------------------
# 👉 Example 2: Changing a middle item
# -------------------------------------------------------

animals = ["dog", "cat", "rabbit", "horse"]
print(animals)

animals[2] = "parrot"     # rabbit → parrot
print(animals)


# -------------------------------------------------------
# 👉 Example 3: Changing the last item
# -------------------------------------------------------

cars = ["Tesla", "BMW", "Audi"]
print(cars)

cars[-1] = "Mercedes"     # Audi → Mercedes
print(cars)


# ------------------------------------------------------
# - You can modify ANY element in the list.
# - Only the selected item changes; the others stay the same.
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Adding Elements to a List
# -------------------------------------------------------

# Python gives multiple ways to add new items to a list.
# The simplest and most used method is: append()


# -------------------------------------------------------
# 📌 1. Appending Elements to the End of a List
# -------------------------------------------------------
# append() always adds the new item to the END of the list.


# 👉 Example 1: Adding a new item
games = ["cricket", "football", "hockey"]
print(games)   # Before adding

games.append("kabaddi")   # Add new item at the end
print(games)              # After adding


# -------------------------------------------------------
# 👉 Example 2: Building a list by appending items
# -------------------------------------------------------

cities = []     # Start with an empty list

cities.append("Hyderabad")
cities.append("Bengaluru")
cities.append("Chennai")
cities.append("Delhi")

print(cities)
# Output:
# ['Hyderabad', 'Bengaluru', 'Chennai', 'Delhi']


# -------------------------------------------------------
# 📝 Why append() is useful?
# -------------------------------------------------------
# - Many programs start with an EMPTY list
# - Users give input while the program runs
# - Each new value is added using append()
#
# Example uses:
# - Adding new registered users
# - Adding new messages to a chat
# - Adding new scores in a game
# - Adding new items to a to-do list
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Inserting Elements into a List
# -------------------------------------------------------

# append() adds items to the END of a list.
# insert() lets you add an item at ANY POSITION in the list.

# Syntax:
# list_name.insert(index, value)


# -------------------------------------------------------
# 👉 Example 1: Insert at the beginning
# -------------------------------------------------------

fruits = ["apple", "banana", "mango"]
fruits.insert(0, "orange")   # Insert at index 0
print(fruits)
# Output: ['orange', 'apple', 'banana', 'mango']


# -------------------------------------------------------
# 👉 Example 2: Insert in the middle
# -------------------------------------------------------

colors = ["red", "blue", "yellow"]
colors.insert(1, "green")    # Insert at index 1
print(colors)
# Output: ['red', 'green', 'blue', 'yellow']


# -------------------------------------------------------
# 👉 Example 3: Insert at the end using insert
# (Not common because append() is easier)
# -------------------------------------------------------

cars = ["Tesla", "BMW", "Audi"]
cars.insert(3, "Mercedes")   # Insert at index 3 (end)
print(cars)
# Output: ['Tesla', 'BMW', 'Audi', 'Mercedes']


# -------------------------------------------------------
# 📝 What happens internally?
# -------------------------------------------------------
# - insert() creates space at the position you choose
# - shifts all remaining items to the right
# - places the new value in that position
# -------------------------------------------------------



# -------------------------------------------------------
# 📌 Removing Elements from a List
# -------------------------------------------------------

# You may need to remove items from a list for many reasons:
# - A game enemy is eliminated
# - A user deletes their account
# - You clear unwanted items from a list
#
# There are multiple ways to remove items.
# Here we learn: the del statement


# -------------------------------------------------------
# 📌 Removing an Item Using del
# -------------------------------------------------------
# del removes an item based on its INDEX.
# Once deleted, the item is gone forever — you cannot access it.


# -------------------------------------------------------
# 👉 Example 1: Remove the first item
# -------------------------------------------------------

languages = ["Python", "Java", "C++", "Go"]
print(languages)

del languages[0]     # Remove "Python"
print(languages)
# Output:
# ['Java', 'C++', 'Go']


# -------------------------------------------------------
# 👉 Example 2: Remove an item from the middle
# -------------------------------------------------------

numbers = [10, 20, 30, 40, 50]
print(numbers)

del numbers[2]       # Remove the 30 (index 2)
print(numbers)
# Output:
# [10, 20, 40, 50]


# -------------------------------------------------------
# 👉 Example 3: Remove the last item
# -------------------------------------------------------

students = ["Vasu", "Arjun", "Praveen"]
print(students)

del students[-1]     # Remove "Praveen"
print(students)
# Output:
# ['Vasu', 'Arjun']


# -------------------------------------------------------
# 📝 Important:
# - del removes the item permanently.
# - You cannot get the deleted value back.
# - Works only when you know the index of the item.
# -------------------------------------------------------



# -------------------------------------------------------
# 📌 Removing an Item Using the pop() Method
# -------------------------------------------------------

# pop() removes the LAST item from a list.
# BUT unlike del, pop() gives the removed value back to you.
#
# This is useful when:
# - You want to use the removed value later
# - You want to transfer items between lists
# - You want to show which item was removed


# -------------------------------------------------------
# 👉 Example 1: Basic pop()
# -------------------------------------------------------

fruits = ["apple", "banana", "mango"]
print(fruits)

popped_fruit = fruits.pop()   # Removes "mango"
print(fruits)                 # List after removing
print(popped_fruit)           # The removed item
# Output:
# ['apple', 'banana', 'mango']
# ['apple', 'banana']
# mango


# -------------------------------------------------------
# 👉 Example 2: Using pop() for a message
# -------------------------------------------------------

cartoons = ["shinchan", "doraemon", "pokemon"]
last_watched = cartoons.pop()

print(f"The last cartoon I watched was {last_watched.title()}.")
# Output: The last cartoon I watched was Pokemon.


# -------------------------------------------------------
# 👉 Example 3: Using pop() from an emptying list
# -------------------------------------------------------

tasks = ["study", "exercise", "coding"]
done_task = tasks.pop()       # Removes "coding"
print(f"Last completed task: {done_task.title()}")
print(tasks)                  # Remaining tasks
# Output:
# Last completed task: Coding
# ['study', 'exercise']


# -------------------------------------------------------
# 📝 Important:
# - pop() removes from the END of the list by default.
# - pop() RETURNS the removed value.
# - pop() is perfect when you want to use the removed item.
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Popping Items from ANY Position in a List
# -------------------------------------------------------

# pop() normally removes the LAST item.
# But if you give it an INDEX, it will remove that specific item.
#
# Syntax:
# popped_item = list_name.pop(index)


# -------------------------------------------------------
# 👉 Example 1: Pop the first item
# -------------------------------------------------------

cars = ["Tesla", "BMW", "Audi", "Mercedes"]

first_car = cars.pop(0)   # Removes item at index 0
print(f"My first car was a {first_car}.")
print(cars)
# Output:
# My first car was a Tesla.
# ['BMW', 'Audi', 'Mercedes']


# -------------------------------------------------------
# 👉 Example 2: Pop a middle item
# -------------------------------------------------------

cities = ["Hyderabad", "Chennai", "Delhi", "Kolkata"]

removed_city = cities.pop(2)    # Removes "Delhi"
print(f"I visited {removed_city} last year.")
print(cities)
# Output:
# I visited Delhi last year.
# ['Hyderabad', 'Chennai', 'Kolkata']


# -------------------------------------------------------
# 👉 Example 3: Pop the second-to-last item
# -------------------------------------------------------

games = ["cricket", "football", "hockey", "kabaddi"]

removed_game = games.pop(-2)   # Removes "hockey"
print(f"I played {removed_game} yesterday.")
print(games)
# Output:
# I played Hockey yesterday.
# ['cricket', 'football', 'kabaddi']


# -------------------------------------------------------
# 📝 del vs pop()
# -------------------------------------------------------
# Use del WHEN:
#   - You just want to delete an item
#   - You don’t need the removed value

# Use pop() WHEN:
#   - You want to use the removed value later
#   - Example: move items between lists, print messages, save removed items
# -------------------------------------------------------



# -------------------------------------------------------
# 📌 Removing an Item by Value (remove())
# -------------------------------------------------------

# Sometimes you don’t know the INDEX of an item,
# but you DO know the VALUE you want to remove.
#
# In that case, use: list_name.remove(value)


# -------------------------------------------------------
# 👉 Example 1: Remove a value directly
# -------------------------------------------------------

fruits = ["apple", "banana", "mango", "orange"]
print(fruits)

fruits.remove("mango")   # Removes "mango" from the list
print(fruits)
# Output:
# ['apple', 'banana', 'mango', 'orange']
# ['apple', 'banana', 'orange']


# -------------------------------------------------------
# 👉 Example 2: Store the value in a variable before removing
# -------------------------------------------------------

languages = ["python", "java", "c++", "ruby"]
print(languages)

not_learning = "ruby"   # Store the value
languages.remove(not_learning)
print(languages)

print(f"\nI removed {not_learning.title()} because I'm not learning it now.")
# Output:
# ['python', 'java', 'c++', 'ruby']
# ['python', 'java', 'c++']
# I removed Ruby because I'm not learning it now.


# -------------------------------------------------------
# 📝 Important Notes:
# -------------------------------------------------------
# ✔ remove() deletes ONLY the FIRST occurrence of the value.
#    Example: If "apple" appears 3 times, only the first one is removed.
#
# ✔ If you want to remove ALL occurrences, you need to use a loop.
#
# ✔ If the value does NOT exist in the list, remove() gives an error.
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Organizing a List in Python
# -------------------------------------------------------

# Lists are often created in random or unpredictable order.
# But sometimes you want to sort them before showing the information.
#
# Python provides several tools for organizing lists.
# Here we start with: sort() → sorts the list permanently.


# -------------------------------------------------------
# 📌 1. Sorting a List Permanently Using sort()
# -------------------------------------------------------
# sort() arranges the list in alphabetical order (A → Z)
# and changes the original list forever.

games = ["cricket", "football", "badminton", "hockey"]
games.sort()
print(games)
# Output:
# ['badminton', 'cricket', 'football', 'hockey']


# -------------------------------------------------------
# 📌 2. Sorting a List in Reverse Order (Z → A)
# -------------------------------------------------------

languages = ["python", "java", "ruby", "c++"]
languages.sort(reverse=True)
print(languages)
# Output:
# ['ruby', 'python', 'java', 'c++']


# -------------------------------------------------------
# ✔ sort() permanently changes the list
# ✔ After sorting, you cannot return to the original order
# ✔ Works best when all items are same type (all strings or all numbers)
# -------------------------------------------------------


# -------------------------------------------------------
# 📌 Sorting a List Temporarily with sorted()
# -------------------------------------------------------

# sorted() returns a NEW list that is sorted.
# It does NOT change the original list.
#
# This is useful when:
# - You want to display data in sorted order
# - But still keep the original order for later use


# -------------------------------------------------------
# 👉 Example 1: Using sorted() to show temporary sorted list
# -------------------------------------------------------

cities = ["hyderabad", "mumbai", "delhi", "chennai"]

print("Original list:")
print(cities)

print("\nTemporarily sorted list:")
print(sorted(cities))

print("\nOriginal list again:")
print(cities)
# Notice: original list did NOT change!


# -------------------------------------------------------
# 👉 Example 2: Using sorted() with reverse=True
# -------------------------------------------------------

languages = ["python", "java", "ruby", "c"]

print("\nReverse sorted (temporary):")
print(sorted(languages, reverse=True))

print("\nOriginal list remains unchanged:")
print(languages)


# -------------------------------------------------------
# ✔ sorted() does NOT modify the original list
# ✔ sorted() returns a NEW sorted version of the list
# ✔ Use sorted() when you only want a temporary sorted view
# -------------------------------------------------------



# -------------------------------------------------------
# 📌 Note About Sorting Lists with Capital Letters
# -------------------------------------------------------

# Sorting lists becomes slightly more complicated when some items
# start with uppercase letters and others with lowercase letters.

# Example:
# ["apple", "Banana", "cherry", "Date"]

# Why?
# - In Python (and most languages), uppercase letters (A–Z)
#   come BEFORE lowercase letters (a–z) in ASCII/Unicode order.
#
# So the list above would sort like this:
# ['Banana', 'Date', 'apple', 'cherry']

# This behavior confuses many beginners because:
# - "apple" should come before "Banana" alphabetically,
#   but because lowercase 'a' has a different ASCII value,
#   the order changes.

# There ARE ways to handle this (like using key=str.lower),
# but that’s more advanced and not needed right now.

# ✔ Important takeaway:
#   Most real-world sorting techniques build on what you learned:
#   - sort()
#   - sorted()
#   - reverse=True



# -------------------------------------------------------
# 📌 Printing a List in Reverse Order (reverse())
# -------------------------------------------------------

# reverse() flips the order of the list.
# It does NOT sort alphabetically — it only reverses the current order.
#
# Example:
# ['a', 'b', 'c']  → ['c', 'b', 'a']


# -------------------------------------------------------
# 👉 Example 1: Basic reverse()
# -------------------------------------------------------

movies = ["inception", "interstellar", "tenet", "memento"]
print("Original list:")
print(movies)

movies.reverse()        # reverse the list order
print("\nReversed list:")
print(movies)


# -------------------------------------------------------
# 👉 Example 2: Reverse again to restore original order
# -------------------------------------------------------

movies.reverse()        # reverse again → back to original
print("\nOriginal order restored:")
print(movies)


# -------------------------------------------------------
# 📝 Important Notes:
# -------------------------------------------------------
# ✔ reverse() changes the list permanently
# ✔ BUT you can get the original order back by calling reverse() again
# ✔ reverse() does NOT sort: it only flips the list
# -------------------------------------------------------



# -------------------------------------------------------
# NOTES: Finding the Length of a List using len()
# -------------------------------------------------------
# - I can find how many items are in a list using the len() function.
# - len() returns the total number of elements inside the list.
# - This is useful when I want to know:
#       * how many users are registered
#       * how many items are left in a game
#       * how much data I have to process
# - Important: Python counts list items starting at 1 when using len(),
#   so there are no off-by-one issues here.

# Example
shopping_list = ["milk", "bread", "eggs", "coffee"]
print(len(shopping_list))   # Output: 4



# -------------------------------------------------------
# 📌 Avoiding Index Errors When Working with Lists
# -------------------------------------------------------

# An IndexError happens when you try to access a position
# that does NOT exist in the list.

# Example:
# A list with 3 items has valid indexes: 0, 1, 2
# Asking for index 3 will cause an error.


# -------------------------------------------------------
# 👉 Example 1: IndexError (trying to access out-of-range index)
# -------------------------------------------------------

fruits = ["apple", "banana", "mango"]
# print(fruits[3])   # ❌ ERROR: index 3 does not exist


# -------------------------------------------------------
# 📌 Why this happens?
# -------------------------------------------------------
# Beginners count items starting from 1:
# 1st → index 1
# 2nd → index 2
# 3rd → index 3
#
# But Python starts from 0:
# 1st → index 0
# 2nd → index 1
# 3rd → index 2


# -------------------------------------------------------
# 👉 Example 2: Correct indexing
# -------------------------------------------------------

print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[2])   # mango


# -------------------------------------------------------
# 📌 Accessing the last item safely
# -------------------------------------------------------
# Use index -1 (always returns the LAST item)

print(fruits[-1])   # mango


# -------------------------------------------------------
# 👉 Example 3: Accessing last item in an empty list → error
# -------------------------------------------------------

empty_list = []
# print(empty_list[-1])   # ❌ ERROR: no last item exists


# -------------------------------------------------------
# 📝 Tips to avoid index errors:
# -------------------------------------------------------
# ✔ Print the list to see what it contains:
print("List:", fruits)

# ✔ Print the length of the list:
print("Length of list:", len(fruits))




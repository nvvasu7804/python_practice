# -------------------------------
# 📌 Python Strings
# -------------------------------

# A *string* in Python is just a sequence of characters.
# It can contain letters, numbers, symbols, spaces — basically any text.

# In Python, anything written inside quotes is considered a string.

# Example 1: Basic strings
string1 = "This is a string."
string2 = 'This is also a string.'

print(string1)
print(string2)

# Python allows both single quotes (' ') and double quotes (" ") for strings.
# This makes it easy to include quotes inside a string.

# Example 2: Using double quotes inside single quotes
example1 = 'I told my friend, "Python is my favorite language!"'
print(example1)

# Example 3: Using single quotes inside double quotes
example2 = "The language 'Python' is named after Monty Python, not the snake."
print(example2)

# Example 4: Apostrophe inside a string
example3 = "One of Python's strengths is its diverse and supportive community."
print(example3)

# Strings are used everywhere in Python:
# - printing messages
# - storing names
# - taking user input
# - working with text data
# and much more.

# ---------------------------------------------------
# 📌 Changing Case in Python Strings
# ---------------------------------------------------

# A string method is an action that Python can perform on a string.
# You call a method using dot notation: variable.method()

# Example 1: title() - Makes the first letter of each word uppercase
city = "hyderabad is a tech hub"
print(city.title())   # Output: Hyderabad Is A Tech Hub


# Example 2: upper() - Converts the entire string to UPPERCASE
message = "python programming"
print(message.upper())   # Output: PYTHON PROGRAMMING


# Example 3: lower() - Converts the entire string to lowercase
greeting = "HELLO EVERYONE!"
print(greeting.lower())   # Output: hello everyone!


# ---------------------------------------------------------
# 📌 Using Variables in Strings (f-strings)
# ---------------------------------------------------------

# Sometimes we want to use the value stored inside a variable *inside a string*.
# Python gives us an easy way to do this using f-strings.

# 👉 To make an f-string, write the letter f before the opening quote:  f" "
# 👉 Put any variable you want to insert inside curly braces { }.


# Example 1: Combine first name and last name inside a string
first_name = "tony"
last_name = "shark"


full_name = f"{first_name} {last_name}"
print(full_name)  # Output: tony stark

# Example 2: Create a greeting message using variables
user = "vasu"
greet_message = f"Welcome, {user.title()}!"
print(greet_message)  # Output: Welcome, Vasu!

# Example 3: Use multiple variables inside one f-string
brand = "apple"
product = "iphone 17"

info = f"The new {brand.title()} {product.title()} is launching soon."
print(info) # Output: The new Apple Iphone 16 is launching soon.


# Example 4: Assign the entire formatted message to a variable
movie = "They Call Him OG"
rating = 9

review = f"The movie {movie.title()} is rated {rating}/10."
print(review) # Output: The movie They Call Him OG is rated 9/10.


# ---------------------------------------------------------
# 📌 NOTE: About Older Python Versions
# ---------------------------------------------------------
# f-strings work only in Python 3.6 and above.
# In Python 3.5 or earlier, use the format() method like this:

old_style_fullname = "{} {}".format(first_name, last_name)
print(old_style_fullname)

# -------------------------------------------------------------
# 📌 Adding Whitespace to Strings – Tabs and Newlines in Python
# -------------------------------------------------------------

# Whitespace = spaces, tabs, and newlines.
# These help make your output neat and easy to read.

# -------------------------------------------------------------
# 👉 1. Adding a TAB using \t
# -------------------------------------------------------------

print("Python") #Normal output
print("\tPython") # Adds a TAB before the text

print("\tHello Vasu") #Tab at the beginning
print("Name:\tVasu") #Tab between words



# -------------------------------------------------------------
# 👉 2. Adding a NEWLINE using \n
# -------------------------------------------------------------

print("Languages:\nPython\nJava\nJavaScript")  # \n moves the text to the next line

print("Fruits:\nApple\nBanana\nMango")
print("Cities:\nHyderabad\nDelhi\nMumbai")

# -------------------------------------------------------------
# 👉 3. Combining TAB and NEWLINE: \n\t
# -------------------------------------------------------------
# \n = new line
# \t = tab

print("Skills:\n\tPython\n\tHTML\n\tCSS")

print("Subjects:\n\tMaths\n\tScience\n\tEnglish") 

# This helps you format your output in a clean and readable way.




# -------------------------------------------------------
# 📌 Stripping Whitespace in Python (rstrip, lstrip, strip)
# -------------------------------------------------------

# Sometimes strings have unwanted spaces.
# Example: 'python '  (space at the end)
# These extra spaces can cause problems when comparing or storing data.

# Python provides three useful methods:
# 1️⃣ rstrip()  → removes spaces from the RIGHT side
# 2️⃣ lstrip()  → removes spaces from the LEFT side
# 3️⃣ strip()   → removes spaces from BOTH sides


# -------------------------------------------------------
# 👉 Example 1: rstrip() – remove spaces on the right
# -------------------------------------------------------

language = "Python  "# Extra spaces at the end
print(language)    # Output: "Python  "
print(language.rstrip()) # Output: "Python"

# Note: rstrip() does NOT change the original variable permanently
print(language)  # Still "Python  "

# To update it permanently:
language = language.rstrip()
print(language)  # Now it's "Python"


# -------------------------------------------------------
# 👉 Example 2: lstrip() – remove spaces on the left
# -------------------------------------------------------

city = "   hyderabad"
print(city)              # Output: "   hyderabad"
print(city.lstrip())     # Output: "hyderabad"


# -------------------------------------------------------
# 👉 Example 3: strip() – remove spaces on BOTH sides
# -------------------------------------------------------

name = "  vasu  "
print(name)              # Output: "  vasu  "
print(name.strip())      # Output: "vasu"

# -------------------------------------------------------
# 👉 Why stripping whitespace is important?
# -------------------------------------------------------

# When users enter data (like usernames), they may add extra spaces.
# Stripping helps clean the input before storing or comparing.

username = "  hacker123  "
clean_username = username.strip()
print(clean_username)    # Output: "hacker123"



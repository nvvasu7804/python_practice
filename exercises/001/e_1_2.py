# -------------------------------------------------
# Typos
# -------------------------------------------------
# Today I experimented with making typos in my hello_world.py file.
# My original code was:
print("Hello World")
#
# First, I tried removing one letter from 'print':
prin("Hello World")
# This gave me an error: NameError: name 'prin' is not defined.
# I realized Python thought 'prin' was a variable or function name,
# but since it doesn’t exist, the program crashed.
#
# Next, I made a typo inside the string:
print("Helo World")
# This ran perfectly fine, but the output was misspelled.
# That taught me that Python doesn’t care about spelling inside strings—
# it just prints whatever text I give it.
#
# Reflection: Typos in function names or syntax break the program,
# while typos inside strings only change the output. This helped me
# understand the difference between errors caused by the code itself
# and harmless mistakes inside data being printed.
#
# -------------------------------------------------
# Lesson learned: Pay close attention to function names and syntax.
# Python is strict about those, but flexible with the text we output.

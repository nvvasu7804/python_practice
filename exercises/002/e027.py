# Stripping Names

name = "\t  Vasu Nallamekala\n  "

print("Original name with whitespace:")
print(name)  # Shows tabs and newlines

print("\nUsing lstrip():")
print(name.lstrip())   # Removes left whitespace

print("\nUsing rstrip():")
print(name.rstrip())   # Removes right whitespace

print("\nUsing strip():")
print(name.strip())    # Removes both sides

# 3-7 Shrinking Guest List: only two guests can be invited, notify removed guests,
# then confirm final guests and clear the list.

guests = ['MS Dhoni', 'Arjun', 'Prasad Devarakonda', 'Praveen', 'Satya', 'Pavan Kalyan']

print("Bad news: the new dinner table won't arrive in time.")
print("I can invite only two people for dinner.\n")

# Remove guests manually (pop one at a time)

removed_guest_1 = guests.pop()      # removes "steve jobs"
print(f"Sorry {removed_guest_1.title()}, I can't invite you to dinner.")

removed_guest_2 = guests.pop()      # removes "satya nadella"
print(f"Sorry {removed_guest_2.title()}, I can't invite you to dinner.")

removed_guest_3 = guests.pop()      # removes "indira gandhi"
print(f"Sorry {removed_guest_3.title()}, I can't invite you to dinner.")

removed_guest_4 = guests.pop()      # removes "mother teresa"
print(f"Sorry {removed_guest_4.title()}, I can't invite you to dinner.")

# Now only two guests remain: index 0 and 1

print("\nPeople still invited:")
print(f"Hello {guests[0].title()}, you're still invited to dinner.")
print(f"Hello {guests[1].title()}, you're still invited to dinner.")

# Remove the last two guests manually using del
del guests[0]
del guests[0]   # after deleting first, second becomes index 0

# Final list (should be empty)
print("\nFinal guest list (should be empty):")
print(guests)
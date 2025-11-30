# 3-6 More Guests: found a bigger table, add three more guests and re-invite


guests = ["Arjun", "Praveen", "Satya"]

print("Good news — I found a bigger dinner table! More people are invited.\n")

# Add one to the beginning
guests.insert(0, "MS Dhoni")

# Add one to the middle
middle_index = len(guests) // 2
guests.insert(middle_index, "Prasad Devarakonda")

# Add one to the end
guests.append("Pavan Kalyan")

# New full invitation list
print("New invitation list:")

print(f"Hello {guests[0].title()}, you'd be warmly invited to dinner.") #Guest-1
print(f"Hello {guests[1].title()}, you'd be warmly invited to dinner.") #Guest-2
print(f"Hello {guests[2].title()}, you'd be warmly invited to dinner.") #Guest-3
print(f"Hello {guests[3].title()}, you'd be warmly invited to dinner.") #Guest-4
print(f"Hello {guests[4].title()}, you'd be warmly invited to dinner.") #Guest-5
print(f"Hello {guests[5].title()}, you'd be warmly invited to dinner.") #Guest-6
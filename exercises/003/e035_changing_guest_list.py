# 3-5 Changing Guest List: one guest can't make it, replace and re-invite

# Original invitations
guests = ["Arjun", "Praveen", "Satya"]

print(f"Hello {guests[0].title()}, please join me for dinner.")
print(f"Hello {guests[1].title()}, please join me for dinner.")
print(f"Hello {guests[2].title()}, please join me for dinner.")

# Suppose the second guest can't make it
cannot_make_it = guests[1]
print(f"\nOh no — {cannot_make_it.title()} can't make it to dinner.")

# Replace that guest with a new guest
guests[1] = "Pavan Kalyan"

# New invitations
print(f"Hello {guests[0].title()}, please join me for dinner.")
print(f"Hello {guests[1].title()}, please join me for dinner.")
print(f"Hello {guests[2].title()}, please join me for dinner.")
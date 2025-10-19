# String – "Name Game" 

# I Create a string with my full name in a fun format
my_name = input("please enter your name :")
print("Original name:", my_name)

# Make it all lowercase
lower_name = my_name.lower()
print("Lowercase name:", lower_name)

# Count how many letters my name has (excluding spaces)
letter_count = len(my_name.replace(" ", ""))
print(f"My name has {letter_count} letters (excluding spaces).")

# Check if my name starts with the same letter as my best friend's
my_friend = "Rozita"
if my_name.strip()[0].lower() == my_friend.strip()[0].lower():
    print("My name and my friend's name start with the same letter!")
else:
    print("My names start with different letters.")
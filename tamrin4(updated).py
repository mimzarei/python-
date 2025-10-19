# Fruit Basket Organizer 

# Make a list of 4 fruits I like
fruits = ["apple", "orange", "pear", "lemon"]
print("My basket:", fruits)

# Add a fifth fruit to my basket
fruits.append("grapes")
print("After adding a fifth fruit:", fruits)

# I ate the second fruit — remove it from the basket
eaten_fruit = fruits.pop(1)  # pop returns the removed item
print(f"I ate the {eaten_fruit}.")
print("After removing the second fruit:", fruits)

# My friend gives me two more fruits. Add them both
new_fruits = ["watermelon", "peach"]
fruits.extend(new_fruits)  # extend is better than a loop for adding multiple items
print("After my friend gave me more fruits:", fruits)

# Print the final list and its length
print("Final fruit basket:", fruits)
print("Total number of fruits:", len(fruits))
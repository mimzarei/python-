# Tuple – "Secret Code Numbers"

# I found a 4-digit secret code and saved it as a tuple
secret_code = (1, 7, 3, 3)
print("Secret code found:", secret_code)

# Check where the number 7 appears in code (its position)
position_7 = secret_code.index(7)
print(f"The number 7 appears at position: {position_7}")

# How many times does the number 3 appear in code?
count_3 = secret_code.count(3)
print(f"The number 3 appears {count_3} times in the code.")
# Range – "Counting Time" 

# Make a list of numbers from 1 to 10
numbers_1 = list(range(1, 11))
print("Numbers from 1 to 10:", numbers_1)

# Count only even numbers from 0 to 20
even_numbers = list(range(0, 21, 2))
print("Even numbers from 0 to 20:", even_numbers)

# Count backward from 10 to 1
countdown = list(range(10, 0, -1))
print("Countdown from 10 to 1:", countdown)

# What’s the total number of values in that countdown?
countdown_total = len(countdown)
print(f"Total numbers in countdown: {countdown_total}")
countdown_sum = sum(countdown)
print(f"Sum of all countdown numbers: {countdown_sum}")
numbers1=list(range(1, 11))
print(numbers1)

numbers2=list(range(21))
for num in numbers2:
    if num % 2 == 0:
        print(num)
        
numbers1.reverse()
print(numbers1)

total= 0
for number in numbers1:
    total= number + total
print(total)
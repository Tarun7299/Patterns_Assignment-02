# 27. Filtering based on Condition
numbers = [12, 45, 7, 23, 56, 18, 90]

large_numbers = []

for number in numbers:
    if number > 21:
        large_numbers.append(number)

print("Numbers:", numbers)
print("Large numbers:", large_numbers)

# 24. Plus Pattern
size = 5
middle = size // 2

for i in range(size):
    for j in range(size):
        if i == middle or j == middle:
            print("*", end="")
        else:
            print(" ", end="")
    print()

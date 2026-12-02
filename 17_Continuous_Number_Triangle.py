# 17. Continuous Number Triangle
rows = 4
number = 1

for i in range(1, rows + 1):
    for j in range(i):
        print(number, end=" ")
        number += 1
    print()

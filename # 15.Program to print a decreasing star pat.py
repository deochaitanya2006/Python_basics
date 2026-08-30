# Program to print a decreasing star pattern

for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
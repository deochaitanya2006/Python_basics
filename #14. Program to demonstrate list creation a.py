# Program to demonstrate list creation and traversal

arr = []
arr = list()
arr = [11, 23, 45, 67, 89]

print(arr)
print(*arr)

for i in range(len(arr)):
    print(arr[i], end=" ")

print()

for i in range(len(arr) - 1, -1, -1):
    print(arr[i], end=" ")
# Program to find the largest of three numbers

length = int(input())
width = int(input())
height = int(input())

if length > width:
    if length > height:
        print(length)
    else:
        print(height)
else:
    if width > height:
        print(width)
    else:
        print(height)
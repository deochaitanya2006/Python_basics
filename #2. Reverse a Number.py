#2. Reverse a Number.
# Program to reverse a number

no = int(input("Enter a number: "))
rev = 0

while no > 0:
    rem = no % 10
    rev = (rev * 10) + rem
    no = no // 10

print("The reverse of the number is:", rev)
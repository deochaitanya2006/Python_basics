# Program to count the total number of digits

no = int(input("Enter a number: "))
count = 0

while no > 0:
    no = no // 10
    count += 1

print("The total number of digits in the number is:", count)
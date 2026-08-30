# Program to check whether a number is an Armstrong number

no = int(input("Enter a number: "))
save = no

sum = 0
count = 0

while no > 0:
    no = no // 10
    count += 1

no = save

while no > 0:
    rem = no % 10
    sum += rem ** count
    no = no // 10

if sum == save:
    print(save, "is an Armstrong number")
else:
    print(save, "is not an Armstrong number")
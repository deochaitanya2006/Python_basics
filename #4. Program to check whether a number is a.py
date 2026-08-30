# Program to check whether a number is a palindrome

no = int(input("Enter a number: "))
save = no
rev = 0

while no > 0:
    rem = no % 10
    rev = (rev * 10) + rem
    no = no // 10

if save == rev:
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")
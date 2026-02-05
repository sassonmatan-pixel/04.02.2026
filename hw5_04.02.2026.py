"""A valid password must include

at least one uppercase letter
at least one lowercase letter
at least one digit
Tasks

Input the password from the user

Check if it is valid using these methods

isupper
islower
isalpha
isdigit
Notes

If the password is valid print valid password
Otherwise print invalid password"""

red = '\033[31m'
rest_color = '\033[0m'
green = '\033[32m'
password = input("Enter password: ")
while True:
    a = 0
    b = 0
    c = 0
    d = 0

    for letter in password:
        if letter.isupper():
            a += 1
        if letter.islower():
            b += 1
        if letter.isdigit():
            c += 1
        if len(password) > 7:
            d += 1

    if a == 0:
        print(red,"you must input at least one uppercase letter")
    if b == 0:
        print(red,"you must input at least one lowercase letter")
    if c == 0:
        print(red,"you must input at least one digit")
    if d == 0:
        print(red,"your password needs 8 or more letters")

    if a > 0 and b > 0 and c > 0 and d > 0:
        break
    else:
        password = input(rest_color + "Enter password:")


print(green,"valid password")
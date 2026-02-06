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

password = input("Enter password: ")
while True:
    a = 0
    b = 0
    c = 0
    for letter in password:
        if letter.isupper():
            a += 1
        if letter.islower():
            b += 1
        if letter.isdigit():
            c += 1
    if a > 0 and b > 0 and c > 0 :
        break
    else:
        password = input("Enter password:")
print("valid password")
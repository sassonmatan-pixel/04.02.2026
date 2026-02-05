# input rating from the user, the range should be 1-5
#   is_valid should be True if in range and False if not in range
#   if is_valid:
#      print('in range')
#   else:
#      print('not in range')
#
# is_best should be True if the rating was 5
#   if is_best:
#      print('highest score')
#   else:
#      print('not highest score')
#
# is_medium should be True if the rating was between 2-4
#   if not is_medium:
#      print('score high or low')
#   else:
#      print('medium score')
print("question 1")
rating = int(input("enter your rating "))
is_valid: bool = 0 < rating <= 5
if is_valid:
    print("in range")
else:
    print("not in range")
print("*" * 40)

print("question 2")
rating = int(input("enter your rating "))
is_best: bool = rating == 5
if is_valid and is_best:
    print("highest score")
else:
    print("not highest score")
print("*" * 40)

print("question 3")
rating = int(input("enter your rating "))
is_medium: bool  = 1 < rating < 5
if is_valid and not is_medium:
    print("score high or low")
else:
    print('medium score')

print("*" * 40)
print("question 4")
num_user: int = int(input("enter number of user: "))
is_positive: bool = num_user > 0
print(is_positive)
if is_positive:
    print("positive")
else:
    print('negative')


print("*" * 40)
print("question 5")
print("program for even number")
num2_user: int = int(input("enter number of user: "))
is_even: bool = num2_user % 2 == 0
if is_even:
    print("even")
else:
    print('not even')


print("*" * 40)
print("question 6")
print("program for prime number")
num3_user: int = int(input("enter number of user: "))
for i in range(num3_user-1, 1, -1):
    is_prime: bool = num3_user % i != 0 and num3_user > 0
    i =+ 1
if is_prime:
    print("prime")
else:
    print('not prime')

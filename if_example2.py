# if + else
import random

num = random.randint(1, 10)
print("random number is", num)
# check for odd
if num % 2 == 1:
    print("number", num, "is odd")
    print("this only shows for odd numbers")
    print("this shows always: thanks for playing")
else:
    print("number", num, "is even")
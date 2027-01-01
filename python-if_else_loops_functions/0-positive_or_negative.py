#!/usr/bin/python3
import random
number = random.randint(-10, 10)
if number > 0:
    statement = "is positive"
elif number < 0:
    statement = "is negative"
else:
    statement = "is zero"
print(number, statement)

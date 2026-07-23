x = 100
x -= 30
x //= 7
print(x)

""" logical thinking qustion
A student passes if their marks are above 40 AND attendance is above 75%. Write code to check. Use these values:
marks = 55
attendance = 80
"""

marks = 55
attendance = 80
# Check if the student passes based on marks and attendance
passes = marks > 40 and attendance > 75
print(passes)

# intresting thing in python 
print(10 % 2)
print(10 % -2)

# but when we try this
print(7 % 3)
print(7 % -3)

""" Different results. Why? In Python,
 the remainder takes the sign of the divisor
   (the second number).
    This is different from C or Java.
    Not something you need to memorize right now
    just know it exists
    so you're not confused when you see it.
"""


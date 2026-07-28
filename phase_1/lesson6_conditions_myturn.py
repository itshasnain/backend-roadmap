# Trace this. What prints and why?
x = 0
y = 5

if x:
    print("A")
elif not x and y > 3:
    print("B")
elif y > 3:
    print("C")
else:
    print("D")

"""
Answer:
As x = 0 means it is false by default
y = 5 means it has some valuse so it is true
the condition of if will not print "A" because x is false and python doesn't go further if condtion is false
the second condition of elif will priint "B" because it says not x and y > 3: means the false value of x becimes true when we use not with x and next is also true because  y=5 in given input which is true ccording to given condtion of y > 3:
because the second condition of elif is true and is printing the output the python will skip to check further elif and else conditions and just print "B"
so the answer is B
"""
# Q2 Spot all the bugs:
"""

score = 75

if score = 100
    print("Perfect")
elif score >= 50:
    print("Pass")
    else:
    print("Fail")

"""
"""
There are two bugs.
first indentation is skipped right after if condition. the correct is this if score = 100:
Second the else is written with tab space it should start without it
    else: # not like this but instead like this
else:
"""

# Write it
"""


A ride-sharing app checks eligibility. The driver is approved if:

Age is between 21 and 60 (inclusive)
Has a valid license
Has no criminal record

Given:

python
age = 25
has_license = True
has_criminal_record = False

Print "Driver Approved" or "Driver Rejected" accordingly.


"""
# The inputs given are age which is 25, has_license which is True and has_criminal_record = which is false
# conditions which i have to implement is age must be between 21 and 60 (inclusively), which is true
# should have a valid_license which is also true according to given input
# should have no criminal_record which is also true according to given input
# Now i need to write it accordingly to check this in program. 
# I will use if else conditions with and, or, not to write it professionaly
# Now the code

age = 25
has_license = True
has_criminal_record = False
if age > 20 and age < 61 and has_license and not has_criminal_record:
    print("Driver Approved")
else:
    print("Driver Rejected")

# Q4. Rewrite using ternary
"""
temperature = 38

if temperature > 37.5:
    condition = "fever"
else:
    condition = "normal"
"""
temperature = 38
condition = "Fever" if temperature > 37.5 else "Normal"
print(condition)

# Q3. rewritting with improvements
age = 25
has_license = True
has_criminal_record = False
is_eligible = (21 <= age <=60) and has_license and not has_criminal_record:
print("Driver Approved" if is_eligible else "Driver Rejected")

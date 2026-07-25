# Scenario 1 --  The Registration Form

"""
A website collects user registration info. Write a program that:

Asks for full name (may have extra spaces)
Asks for age
Asks for email (may have uppercase letters)

Then prints a clean summary like this:
===== Registration Summary =====
Name    : Mian Hasnain
Age     : 20
Email   : mian@gmail.com
Adult   : True
Username: mian_hasnain

Requirements:

Name must be stripped and title-cased
Email must be lowercased
Adult is True if age is 18 or above
Username is the name with spaces replaced by underscores, all lowercase

"""
"""
Name = input("  Enter the user name:  ")
age = int(input("Enter your age:  "))
email = input("Enter you email address:  ")
Name = Name.strip().title()
email = email.lower()
Username = Name.replace(' ','_').lower()
is_adult = age >= 18
print("  ==== Registration Summary ====  ")
print(f"Name   : {Name}")
print(f"age   : {age}")
print(f"Email   : {email}")
print(f"Adult   : {is_adult}")
print(f"Username   : {Username}")


# Another optimized way -- production ready to solve this

name = " ".join(input("Enter the Name : ").split()).title()
age = int(input("Enter the  Age : "))
email = input("Enter your email-address : ").lower().strip()
# Handles "Mian   Hasnain" -> ["mian", "hasnain"] -> "mian_hasnain"
username = "_".join(name.lower().split())
is_adult = age >=18
print("\n===== Registration Summary =====")
print(f"Name    : {name}")
print(f"Age     : {age}")
print(f"Email   : {email}")
print(f"Adult   : {is_adult}")
print(f"Username: {username}")
"""
# Scenario 2 -- The Receipt Generator
"""
A small shop needs a receipt printer. Write a program that:

Asks for item name
Asks for price per unit (decimal number)
Asks for quantity (whole number)
======== RECEIPT ========
Item     : Chai
Price    : Rs. 50.0
Quantity : 3
Subtotal : Rs. 150.0
Tax (17%): Rs. 25.5
Total    : Rs. 175.5
=========================

Requirements:

All currency amounts formatted to 1 decimal place
Tax is 17% of subtotal
Use f-strings throughout

"""

item = input("Please write the ITEM name: ").strip().title()
price_per_unit = float(input("Please write the price per unit(decimal number): "))
quantity = int(input("Enter the quantity of your item: "))
subtotal = price_per_unit * quantity
TAX_RATE = 0.17
tax_amount = subtotal * TAX_RATE
total = subtotal + tax_amount
print("\n======== RECEIPT ========")
print(f"Item     : {item}")
print(f"Price    : Rs. {price_per_unit:.1f}")
print(f"Quantity : {quantity}")
print(f"Subtotal : Rs. {subtotal:.1f}")
print(f"Tax (17%): Rs. {tax_amount:.1f}")
print(f"Total    : Rs. {total:.1f}")
print("=========================")

# Scenario 3 -- The Password Checker

# 1. Collect user input
password = input("Create a password: ")

# 2. Analyze the password
length = len(password)
has_uppercase = password.lower() != password
has_digit = (
    "0" in password or "1" in password or "2" in password or "3" in password or "4" in password or
    "5" in password or "6" in password or "7" in password or "8" in password or "9" in password
)

# 3. Check strength using logical AND
is_strong = (length >= 8) and has_uppercase and has_digit

# 4. Output report
print("\nPassword Analysis:")
print(f"Length        : {length}")
print(f"Has uppercase : {has_uppercase}")
print(f"Has digit     : {has_digit}")
print(f"Is strong     : {is_strong}")

# Scenario 4  -- Logic Building (No Code Needed )
"""
Q1: A cinema gives discount if age is below 12 OR above 60. 
Full price otherwise. 
How do you write this condition using what you know?
"""
"""
Answer: I will write this condition using or operator becuase in AND operator
both conditions must be true so i will write like this
discount = age < 12 or age > 60

You have a string "2026-07-20". 
Using only slicing, how do you extract the year, month, and day separately?
What indexes would you use?


Answer: i will use .split() method to separate the dash (-)
and find the order like first year then month and then date
then i will print using f string giving index of month which is 1 and day which is 2

Q3: A student's grade is calculated as:

90 and above → A
80-89 → B
70-79 → C
Below 70 → F

You only know if/else basics so far. 
Can you think of the logic structure you'd need? Don't code it — 
just describe the steps in order.

Answer: i will write like this if i know basic if/else
if(age>=90):
print("A")
elif(age>=80 and age<90)
print("B"):
elif(age>=70 and age<80)
print("C"):
else():
print("F")
"""

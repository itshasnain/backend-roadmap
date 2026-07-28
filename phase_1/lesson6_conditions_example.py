# Examples questions to build logic of and, or , not with if else condtions

# Rule 1: and = both must be true
"""
CORRECT_USER = "admin"
CORRECT_PASS = "hasni123"
username = "admin"
password = "hasni123"
if username == CORRECT_USER and password == CORRECT_PASS:
    print("Login Sucessful")

"""



"""
email = "hasni"
password = ""

if not email or not password:
    print("Fill all fields")


"""
"""
# if the person is either one the acces will be granted
is_admin = False
is_owner = True
if is_admin or is_owner:
    print("Access")

"""
# Real Backend Example:

username = input("Username: ").strip()
password = input("Password: ").strip()

CORRECT_USER = "admin"
CORRECT_PASS = "secret123"

if not username or not password:
    print("Fields are empty")
elif username == CORRECT_USER and password == CORRECT_PASS:
    print("Login Sucessfull")
elif username == CORRECT_USER:
    print("Wrong Password")
else:
    print("User not Found")
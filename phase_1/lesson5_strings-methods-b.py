text = " Hello, World! "

# Case
print(text.upper()) # " HELLO, WORLD! "
print(text.lower()) # " hello, world "
print(text.title()) # " Hello, World "

# Whitespace
print(text.strip())  # removes space from both ends
print(text.lstrip()) # left only
print(text.rstrip()) # right only

# Search
print(text.find("World")) # 9 → index where it starts. -1 if not found
print(text.count("1"))    # 3 → how many times "1" appears
print("Hello" in text) # True → membership check

# Replace
print(text.replace("World", "Python")) # " Hello, Python! "

# Split -- Very important for backend work
csv = "Hasnain,23,Jhang,CS"
parts = csv.split(",") # ['Hasnain', '20', 'Jhang', 'cs']
print(parts)
print(parts[0]) # Hasnain
print(parts[:3]) # first 3..

# Join -- opposite of split
words = ["Python", "is", "powerful"]
sentence = " ".join(words) # "Python is powerful"
print(sentence)

# Check content

print("hello1223".isalpha()) # False → not all letters
print("hello".isalpha())  # True
print("123".isdigit()) # True
print(text.startswith(" Hello")) # True
print(text.endswith(" ")) # True

# important -- String methods do NOT modify the original. They return a new string:

name = "hasnain"
name.upper()  # does nothing to name
print(name) # still "hasnain"

name = name.upper() # now name is updated
print(name)

# f-strings (modern, prefered, use this)

name = "Hasnain"
semester = 7
print(f"My name is {name} and semester is {semester}")

# more example of f-strings
price = 9.99
quantity = 3

print(f"Total: {price * quantity}") # expressions work
print(f"Total: {price * quantity:.3f}") # Format to 3 decimal places
print(f"Name: {name.upper()}")  # method works inside
print(f"{'Hasnain':>20}") # right align in 20 chars

# Escape chracters

print("He said \"hello\"") # He said "hello"
print('it\'s working') # It's working
print("Line 1\nLine 2") # newline
print("Col1\tCol2")  # tab
print("Back\\slash") # backslash
print("\u0627") # Unicode — Arabic letter Alif (اردو support)

# len() -- Length of string

name = "Hasnain"
print(len(name)) # 7

print(len("")) # 0
print(len("  ")) # 2 → spaces count

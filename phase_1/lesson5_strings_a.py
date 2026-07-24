"""
String
A string is a sequence of characters.
Python stores it as an ordered collection
where every character has a position number called an index.
H  a  s  n  a  i  n
0  1  2  3  4  5  6
"""

# Creating strings

single = 'hello'
double = "hello"   # same thing as single
multi = """Line1
Line2
Line3"""           # preserves line breaks
empty = ""         # valid empty strings

# Indexing — Accessing Single Characters

name = "Hasnain"
print(name[0]) # H → first chracter
print(name[1]) # a
print(name[6]) # n → Last chracter

# Negative Indexing -- Python's gift for us

print(name[-1]) # n → Last chracter
print(name[-2]) # second to last
print(name[-7]) # H → same as [0]

# Negative indexing counts from the right. you i'll use [-1] constantly in the code

name = "Hasnain"

print(name[0:3])    # Has  → index 0,1,2 (end is EXCLUDED)
print(name[2:5])    # sna
print(name[:4])     # Hasn → start defaults to 0
print(name[4:])     # ain  → end defaults to last
print(name[:])      # Hasnain → full copy
print(name[::2])    # Hsai → every 2nd character
print(name[::-1])   # niansaH → reversed!

# Slicing -- Extracting parts of a string
# syntax: string[start:end:step]

name = "Hasnain"

print(name[0:3]) # Has  → index 0,1,2 (end is excluded)
print(name[2:5]) # sna
print(name[:4])  # Hasn → start defaults to 0
print(name[4:])  # ain  → end defaults to last
print(name[:])   # Hasnain → full copy
print(name[::2]) # Hsai → every 2nd chracter
print(name[::-1])# niansaH → reversed!

# Strings are immutable
"""
This is critical.Once a string is created
you cannot change individual chracters
"""
# Example
"""
name = "Hasnain"
name[0] = "M" # CRASH -- TYPE ERROR 

"""

# You can only create a new string:

name = "Hasnain"
name = "M" + name[1:]
print(name)
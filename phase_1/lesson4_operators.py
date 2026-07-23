# Arithmetic Operators
a = 17
b = 5

print(a + b)    # 22  — addition
print(a - b)    # 12  — subtraction
print(a * b)    # 85  — multiplication
print(a / b)    # 3.4 — division (ALWAYS returns float)
print(a // b)   # 3   — floor division (drops decimal)
print(a % b)    # 2   — modulo (remainder)
print(a ** b)   # 1419857 — exponent (17 to the power 5)

# / vs // — critical difference:
print(10 / 2)       # 5.0  ← always float, even if result is whole
print(10 // 2)     # 5   ← integer, decimal chopped off
print(7 // 2)   # 3   ← NOT 3.5, NOT 4. Chopped.

# Comparison Operators

x = 10
y = 20

print(x == y)   # False — equal to
print(x != y)   # True  — not equal to
print(x > y)    # False — greater than
print(x < y)    # True  — less than
print(x >= 10)  # True  — greater than or equal
print(x <= 9)   # False — less than or equal

# Logical Operators

age = 20
has_id = True

# add -- BOTH must be true
print(age >=18 and has_id)
# or -- at least one must be true
print(age >=18 and has_id)
# not -- flips true to false and vice versa
print(not has_id)
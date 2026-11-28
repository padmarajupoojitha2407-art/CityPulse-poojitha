# ---------- Arithmetic Operators ----------
a = 10
b = 3

print("Arithmetic")
print(a + b)   # 13
print(a - b)   # 7
print(a * b)   # 30
print(a / b)   # 3.3333333333333335
print(a // b)  # 3
print(a % b)   # 1
print(a ** b)  # 1000

# ---------- Comparison Operators ----------
print("\nComparison")
print(5 == 5)  # True
print(5 != 3)  # True
print(7 > 4)   # True
print(3 < 1)   # False
print(5 >= 5)  # True
print(4 <= 3)  # False

# ---------- Logical Operators ----------
age = 20
has_id = True
is_admin = False
is_teacher = True
is_banned = False

print("\nLogical")
print(age > 18 and has_id)      # True  (both are True)
print(is_admin or is_teacher)   # True  (at least one is True)
print(not is_banned)            # True  (False reversed)



# Here are the truth tables, where 0 = False and 1 = True.

# and: True only if both are True
# A	B	A and B
# 0	0	0
# 0	1	0
# 1	0	0
# 1	1	1 ✅

# 👉 It's like multiplication: 1 × 1 = 1, and anything × 0 = 0.

# or: True if at least one is True
# A	B	A or B
# 0	0	0
# 0	1	1 ✅
# 1	0	1 ✅
# 1	1	1 ✅

# 👉 It's False only when both are 0.

# not: reverses the value
# A	not A
# 0	1
# 1	0

# Easy way to remember:

# and → one 0 makes it 0
# or → one 1 makes it 1
# not → flip it



# Check it in Python:
print(False and False)  # False
print(False and True)   # False
print(True and False)   # False
print(True and True)    # True

print(False or False)   # False
print(False or True)    # True
print(True or False)    # True
print(True or True)     # True

print(not True)         # False
print(not False)        # True


# ---------- Assignment Operators ----------
print("\nAssignment")
x = 5          # assign
print(x)       # 5

x += 3         # x = x + 3
print(x)       # 8

x -= 2         # x = x - 2
print(x)       # 6

x *= 4         # x = x * 4
print(x)       # 24



# Putting It All Together
marks = 78
is_passed = marks >= 40
has_good_score = marks >= 75

print(is_passed)                      # True
print(has_good_score)                 # True
print(is_passed and has_good_score)   # True

bonus = 5
marks += bonus
print(f"Marks after bonus: {marks}")  # 83
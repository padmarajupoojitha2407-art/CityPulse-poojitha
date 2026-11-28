# Arithmetic Operators
num1 = 17
num2 = 4

print("Arithmetic")
print(num1 + num2)   # 21
print(num1 - num2)   # 13
print(num1 * num2)   # 68
print(num1 / num2)   # 4.25
print(num1 // num2)  # 4
print(num1 % num2)   # 1
print(num1 ** num2)  # 83521

#  Comparison Operators
p = 12
q = 20

print("\nComparison")
print(p == q)   # False
print(p != q)   # True
print(p > q)    # False
print(p < q)    # True
print(p >= 12)  # True
print(q <= 15)  # False

# Logical Operators 
marks = 75
has_hall_ticket = True
is_monitor = False
is_class_rep = False
is_absent = False

print("\nLogical")
print(marks >= 40 and has_hall_ticket)  # True  (both are True)
print(is_monitor or is_class_rep)       # False (both are False)
print(not is_absent)                    # True  (False reversed)

# rules for logical operators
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







# Assignment Operators 
print("\nAssignment")
score = 10      # assign
print(score)    # 10

score += 5      # score = score + 5
print(score)    # 15

score -= 3      # score = score - 3
print(score)    # 12

score *= 3      # score = score * 3
print(score)    # 36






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
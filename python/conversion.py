# 1. String to integer
a = "5"
b = int(a)
print(b, type(b))        # 5 <class 'int'>

# 2. String to float
c = "3.14"
d = float(c)
print(d, type(d))        # 3.14 <class 'float'>

# 3. Number (int) to string
e = 100
f = str(e)
print(f, type(f))        # 100 <class 'str'>

# 4. Float to string
g = 3.14
h = str(g)
print(h, type(h))        # 3.14 <class 'str'>

# 5. Integer to float
i = 5
j = float(i)
print(j, type(j))        # 5.0 <class 'float'>

# 6. Float to integer (cuts off the decimal, doesn't round)
k = 9.99
l = int(k)
print(l, type(l))        # 9 <class 'int'>


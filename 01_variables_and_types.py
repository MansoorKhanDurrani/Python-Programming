## 01 - Basics: variables & types

# 1.1 Warm-up
# ---------------------------
name = "Mansoor"
age = 22
height = 1.7

print(f"{name} is {age} and {height}m tall")

# ---------------------------
# 1.2 Type detective
# ---------------------------
a = 7
b = 7.0
c = "7"
d = True
e = None

# Predictions (before checking):
# a -> int
# b -> float
# c -> str
# d -> bool
# e -> NoneType

print(type(a))   # <class 'int'>
print(type(b))   # <class 'float'>
print(type(c))   # <class 'str'>
print(type(d))   # <class 'bool'>
print(type(e))   # <class 'NoneType'>
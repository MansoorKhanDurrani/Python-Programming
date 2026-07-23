## 06 - Generators

# ---------------------------
# 6.1 countdown
# ---------------------------
def countdown(n):
    """Yield n, n-1, ..., 1."""
    while n >= 1:
        yield n
        n -= 1


for value in countdown(5):
    print(value)


# ---------------------------
# 6.2 Even numbers forever
# ---------------------------
def evens():
    """Yield 0, 2, 4, 6, ... endlessly."""
    n = 0
    while True:
        yield n
        n += 2


counter = 0
for value in evens():
    if counter == 5:
        break
    print(value)
    counter += 1


# ---------------------------
# 6.3 List vs generator
# ---------------------------
squares_list = [x ** 2 for x in range(10)]        # list comprehension
squares_gen = (x ** 2 for x in range(10))         # generator expression

print(squares_list)   # prints the full list of squares: [0, 1, 4, ..., 81]
print(squares_gen)    # prints a generator object, e.g. <generator object <genexpr> at 0x...>

# Difference:
# - squares_list is a list: all 10 squares are computed immediately
#   and stored in memory, so printing it shows every value.
# - squares_gen is a generator: it does NOT compute any values yet.
#   Printing it just shows the generator object itself, because the
#   values are produced lazily (one at a time) only when you iterate
#   over it (e.g. with a for loop or next()).
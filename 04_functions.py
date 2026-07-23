## 04 - Functions

# ---------------------------
# 4.1 is_even
# ---------------------------
def is_even(n):
    """Return True if n is even, else False."""
    return n % 2 == 0


print(is_even(4))   # True
print(is_even(7))   # False


# ---------------------------
# 4.2 Greeter with a default
# ---------------------------
def greet(name, greeting="Hello"):
    """Return a greeting message for name, using greeting (default 'Hello')."""
    return f"{greeting}, {name}!"


print(greet("mansoor"))          # "Hello, mansoor!"
print(greet("Saad", "Hi"))    # "Hi, Saad!"


# ---------------------------
# 4.3 Max of a list (no built-in)
# ---------------------------
def my_max(numbers):
    """Return the largest number in a list without using Python's built-in max()."""
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest


print(my_max([3, 7, 2, 9, 4]))   # 9
print(my_max([-5, -1, -10]))     # -1


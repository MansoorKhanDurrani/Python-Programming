## 07 - Decorators

# ---------------------------
# 7.1 A function that takes a function
# ---------------------------
def run_twice(func):
    """Call the given function two times."""
    func()
    func()


def say_hi():
    print("hi")


run_twice(say_hi)


# ---------------------------
# 7.2 Your first decorator
# ---------------------------
def announce(func):
    def wrapper(*args, **kwargs):
        print("Calling...")
        result = func(*args, **kwargs)
        print("Done!")
        return result
    return wrapper


@announce
def add(a, b):
    return a + b


print(add(3, 4))   # Calling... / Done! / 7


# ---------------------------
# 7.3 Timer decorator
# ---------------------------
import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper


@timer
def count_to_a_few_million():
    total = 0
    for i in range(3_000_000):
        total += i
    return total


count_to_a_few_million()


# ---------------------------
# 7.4 Read a decorator in the wild
# ---------------------------
def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper


@shout
def greet(name):
    return f"hello, {name}"


print(greet("ada"))

# Explanation:
# shout wraps greet so that whatever string greet() would normally return
# gets converted to uppercase before being returned. greet("ada") normally
# returns "hello, ada", but because of the @shout decorator, the wrapper
# calls greet(), takes that result, and calls .upper() on it.
# So print(greet("ada")) prints: HELLO, ADA
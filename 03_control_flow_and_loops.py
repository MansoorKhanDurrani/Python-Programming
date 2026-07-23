# -*- coding: utf-8 -*-
"""
Created on Thu Jul 23 18:51:25 2026

@author: Mansoor
"""

## 03 - Control flow & loops

# ---------------------------
# 3.1 FizzBuzz
# ---------------------------
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


# ---------------------------
# 3.2 Sum the evens
# ---------------------------
total = 0
for n in range(1, 101):
    if n % 2 == 0:
        total += n
print(f"Sum of evens (loop): {total}")

# one-line version using list comprehension + sum()
total_comprehension = sum(n for n in range(1, 101) if n % 2 == 0)
print(f"Sum of evens (comprehension): {total_comprehension}")


# ---------------------------
# 3.3 Comprehension practice
# ---------------------------
words = ["hi", "hello", "hey", "howdy"]

long_words_upper = [word.upper() for word in words if len(word) > 3]
print(long_words_upper)
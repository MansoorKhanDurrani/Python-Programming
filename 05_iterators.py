
## 05 - Iterators

# ---------------------------
# 5.1 Manual walk
# ---------------------------
letters = ["a", "b", "c"]
it = iter(letters)

print(next(it))   # "a"
print(next(it))   # "b"
print(next(it))   # "c"

# What happens on the fourth call?
# Calling next(it) a fourth time raises:
#   StopIteration
# because the iterator has no more items left to give.
# Uncomment the line below to see the error yourself:
# print(next(it))


# ---------------------------
# 5.2 Rebuild the for-loop
# ---------------------------
letters2 = ["a", "b", "c"]
it2 = iter(letters2)

while True:
    try:
        item = next(it2)
        print(item)
    except StopIteration:
        # No more items left, so stop the loop
        break
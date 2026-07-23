## 02 - Data structures

# ---------------------------
# 2.1 List basics
# ---------------------------
colors = ["red", "green", "blue"]

colors.append("yellow")          # add "yellow" to the end
colors.insert(0, "black")        # insert "black" at the very front

print(f"Number of colors: {len(colors)}")
print(f"Last color: {colors[-1]}")   # print last color without counting


# ---------------------------
# 2.2 Word frequency (dict)
# ---------------------------
text = "the cat sat on the mat the cat purred"

word_count = {}
for word in text.split():
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)
# expected: {"the": 3, "cat": 2, "sat": 1, "on": 1, "mat": 1, "purred": 1}


# ---------------------------
# 2.3 Remove duplicates (set)
# ---------------------------
nums = [4, 2, 7, 2, 9, 4, 4, 1]

unique_nums = list(set(nums))
print(f"Unique values: {unique_nums}")
print(f"Is 7 in the list? {7 in nums}")


# ---------------------------
# 2.4 Pick the right container
# ---------------------------
# a) The RGB value of a single fixed color.
#    -> tuple: fixed number of values (r, g, b) that shouldn't change (immutable).

# b) A phone book (name -> number).
#    -> dict: maps a key (name) to a value (number) for fast lookup.

# c) The list of tags on a blog post, where duplicates make no sense.
#    -> set: automatically keeps only unique values, no duplicates allowed.

# d) A to-do list you'll reorder and add to all day.
#    -> list: ordered and mutable, easy to append/reorder items.
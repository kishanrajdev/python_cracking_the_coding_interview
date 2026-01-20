# implement an algorithnm to determine if string has all unique characters
from operator import truediv


# Using additional data-structure (set)

def string_has_unique_chars(text):
    unique_set = set()

    for ch in text:
        if ch in unique_set:
            return False
        unique_set.add(ch)

    return True

# one liner
def string_has_unique_chars_1(text):
    unique_set = set(text)
    return len(text) == len(unique_set)

# without using additional data structure
def string_has_unique_chars_2(text):
    ch_list = list(text)
    ch_list.sort()
    prev_ch = None
    for ch in ch_list:
        if prev_ch == ch:
            return False
        prev_ch = ch
    return True

# PYTHONIC way
def string_has_unique_chars_3(text):
    text = sorted(text)
    gen = (ch1 != ch2 for ch1, ch2 in zip(text, text[1:]))
    return all(gen)

print(string_has_unique_chars('foobar'))
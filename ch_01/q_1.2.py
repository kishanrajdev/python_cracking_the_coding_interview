# Given 2 strings, check if one is permutation of other
from collections import Counter


def check_if_strings_are_permutations(text1, text2):
    dict1 = dict()
    for ch in text1:
        if ch in dict1:
            dict1[ch] += 1
        else:
            dict1[ch] = 1

    dict2 = dict()
    for ch in text2:
        if ch in dict2:
            dict2[ch] += 1
        else:
            dict2[ch] = 1

    return dict1 == dict2

# Improvement - use just 1 dict instead of 1, reduce comparison time and space complexity

def check_if_strings_are_permutations_2(text1, text2):
    if len(text1) == len(text2):
        return False

    freq = dict()
    for ch in text1:
        freq[ch] = freq.get(ch, 0) + 1

    for ch in text2:
        if ch not in freq:
            return False
        freq[ch] -= 1
        if freq[ch] < 0:
            return False
    return True


# PYTHONIC way
def check_if_strings_are_permutations_3(text1, text2):
    return Counter(text1) == Counter(text2)

print(check_if_strings_are_permutations_3("POLO", "LOPO"))
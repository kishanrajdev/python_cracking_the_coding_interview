# given a string check if it is a permutation of palindrome or not
from collections import Counter

def check_if_permute_of_palindrome(text):
    char_counts = Counter(ch for ch in text if ch.strip() != "")
    count = 0
    for ch in char_counts:
        if char_counts[ch] % 2 == 1:
            count += 1
        if count > 1:
            return False
    return True

print(check_if_permute_of_palindrome("taco  catbb"))

# using sum: 0 for even, add 1 for odd
def check_if_permute_of_palindrome_2(text):
    char_counts = Counter(ch for ch in text if ch.strip() != "")
    odds = sum(ch_len % 2 for ch_len in char_counts.values())
    return odds < 2

print(check_if_permute_of_palindrome_2("taco  catbbb"))

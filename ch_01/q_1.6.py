# string compression
# aabccccaaa -> a2b1c4a3

def string_compression(text1):
    idx = 0
    current_char = None
    current_char_count = 0
    compressed_str = ""
    while idx < len(text1):
        if current_char != text1[idx]:
            if current_char:
                compressed_str = compressed_str + current_char + str(current_char_count)
            current_char = text1[idx]
            current_char_count = 0

        current_char_count += 1
        idx += 1

    if current_char is not None:
        compressed_str += current_char + str(current_char_count)

    return compressed_str

print(string_compression("aabccccaaa"))

# The issue with above implementation - string concatination, use list, append and join. The concatination is expensive in python, as strings are immutable and it creates new string everytime.
def string_compression_2(text):
    if not text:
        return ""

    current_char = text[0]
    current_char_count = 1
    compressed_str_list = []

    for ch in text[1:]:
        if ch == current_char:
            current_char_count += 1
        else:
            compressed_str_list.append(current_char + str(current_char_count))
            current_char = ch
            current_char_count = 1

    # append for last run
    compressed_str_list.append(current_char + str(current_char_count))
    return "".join(compressed_str_list)

print(string_compression_2("aabccccaaa"))
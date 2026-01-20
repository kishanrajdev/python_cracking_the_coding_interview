# One away - check if 2 strings one edit away (add, remove, update)

def check_if_one_edit_away(text1, text2):
    if text1 == text2:
        # check abc == abc
        return False
    if len(text1) == len(text2):
        return check_if_one_update(text1, text2)

    if abs(len(text2) - len(text1)) == 1:
        if len(text1) > len(text2):
            return check_if_one_remove(text1, text2)
        else:
            return check_if_one_add(text1, text2)

    return False

def check_if_one_update(text1, text2):
    counter = 0
    for idx in range(len(text1)):
        if text1[idx] != text2[idx]:
            counter += 1
            if counter > 1:
                return False
    return True

def check_if_one_add(text1, text2):
    idx1  = 0
    idx2 = 0
    mismatch = 0
    while idx1 < len(text1) and idx2 < len(text2):
        if text1[idx1] == text2[idx2]:
            idx1 += 1
            idx2 += 1
        else:
            mismatch += 1
            idx2 += 1

            if mismatch > 1:
                return False

    return True

def check_if_one_remove(text1, text2):
    idx1 = 0
    idx2 = 0
    mismatch = 0
    while idx1 < len(text1) and idx2 < len(text2):
        if text1[idx1] == text2[idx2]:
            idx1 += 1
            idx2 += 1
        else:
            mismatch += 1
            idx1 += 1

            if mismatch > 1:
                return False

    return True

print(check_if_one_edit_away("pale", "pales"))
print(check_if_one_edit_away("pale", "ple"))
print(check_if_one_edit_away("abc", "abc"))
print(check_if_one_edit_away("pale", "bake"))
print(check_if_one_edit_away("abc", "abdc"))

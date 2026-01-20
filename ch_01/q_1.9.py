# check if one string is a rotation of other
# e.g. waterbottle, erbottlewat: True

def rotate_string(text: str, chars_to_rotate):
    lstring = text[:chars_to_rotate]
    rstring = text[chars_to_rotate:]
    return rstring + lstring

def check_if_strings_are_rotation(t1, t2):
    for i in range(len(t1)):
        if rotate_string(t1, i) == t2:
            return True
    return False

#  erbottlewat + erbottlewat = erbottlewaterbottlewat -- contains original string
def check_if_strings_are_rotation_2(t1, t2):
    big_t = t1 + t1
    return len(t1) == len(t2) and t2 in big_t

print(check_if_strings_are_rotation("waterbottle", "erbottlewat"))
print(check_if_strings_are_rotation("waterbottle", "waterbottle"))
print(check_if_strings_are_rotation("waterbottle", "erbottleate"))

print("implementation 2 ------")
print(check_if_strings_are_rotation_2("waterbottle", "erbottlewat"))
print(check_if_strings_are_rotation_2("waterbottle", "waterbottle"))
print(check_if_strings_are_rotation_2("waterbottle", "erbottleate"))

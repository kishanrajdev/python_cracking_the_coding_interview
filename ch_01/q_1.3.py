# URLify

def urlify(text):
    # text = text.strip()
    word_list= text.split()
    text = "%20".join(word_list)
    # text = "%20".join(filter(lambda word: word != "", word_list))
    return text

print(urlify("Mr John Smith   "))
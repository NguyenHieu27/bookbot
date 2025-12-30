def get_num_words(book_text):
    words = book_text.split()
    count = len(words)
    return "Found " + str(count) + " total words"

def sort_on(item):
    return item[1]

def get_char_count(book_text):
    lower_text = book_text.lower()
    char_count = {}

    for char in lower_text:
        if char is not ' ' and char.isalpha():
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1

    sorted_char_count = sorted(char_count.items(), key=sort_on, reverse=True)
    return sorted_char_count
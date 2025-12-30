from stats import get_num_words, get_char_count
import sys

def get_book_text(path):
    with open(path, "r") as file:
        return file.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    # print(get_num_words(book_text))
    # print(get_char_count(book_text))

    print("============ BOOKBOT ============")
    print("Analyzing book found at " + book_path + "...")
    print("----------- Word Count ----------")
    print(get_num_words(book_text))
    print("--------- Character Count -------")
    char_dict = get_char_count(book_text)
    for char, count in char_dict:
        print(f"{char}: {count}")
    print("============= END ===============")

if __name__ == "__main__":
    main()
import sys
from stats import return_word_count, return_character_count, sort_character_count

DEFAULT_FILE = "books/frankenstein.txt"


def get_book_text(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as file:
        text = file.read()
        return text


def main():
    # Check if a file path argument was provided
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        print("Please provide a file path as a command line argument.")
        sys.exit(1)
    
    filepath = sys.argv[1]

    try:
        text = get_book_text(filepath)
    except FileNotFoundError:
        print(f"Error: file not found: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file {filepath}: {e}")
        sys.exit(1)

    num_words = return_word_count(text)
    char_count = return_character_count(text)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("----------- Character Count -------")

    sorted_list = sort_character_count(char_count)

    # Print each character and its count on a separate line (alphabetical only)
    for item in sorted_list:
        ch = item.get("char")
        if isinstance(ch, str) and ch.isalpha():
            print(f"{ch}: {item.get('num')}")

    print("============= END ===============")



if __name__ == "__main__":
    main()
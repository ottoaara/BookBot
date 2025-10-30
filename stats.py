

def return_word_count(text: str)-> int:
    words = text.split()
    return len(words)

"""Add a new function to your stats.py file that takes the dictionary of characters and their counts and 
returns a sorted list of dictionaries.
Each dictionary should have two key-value pairs: one for the character itself and one for that character's count 
(e.g. {"char": "b", "num": 4868}).
Use the .sort() method:
Use a helper function to return the "num" key of each dictionary for comparison.
Sort the list from greatest to least by the count.
Import and call the function in main.py, and capture the result.
Print the report to the console as shown above. If the character is not an alphabetical character 
(using the .isalpha() method), just skip it. (Be sure to match the expected output in the CLI tests!)
Run and submit the CLI tests.
    """
    
def sort_character_count(char_count: dict) -> list: 
    list_of_dicts = []
    for char in char_count: 
         list_of_dicts.append({"char": char, "num": char_count[char]})
    list_of_dicts.sort(key=lambda x: x["num"], reverse=True)
    return list_of_dicts

def return_character_count(text: str) -> dict:
    char_count = {}
    for char in text.lower():
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count
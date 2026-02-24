# Ask user for a sentence
sentence = input("Enter a sentence: ")

# Original sentence
original = sentence

# Total characters (with spaces)
chars_with_spaces = len(sentence)

# Total characters (without spaces)
chars_without_spaces = len(sentence.replace(" ", ""))

# Split sentence into words
words_list = sentence.split()

# Total words
total_words = len(words_list)

# Uppercase, lowercase, and title case
uppercase = sentence.upper()
lowercase = sentence.lower()
title_case = sentence.title()

# First and last word (handle empty input safely)
if total_words > 0:
    first_word = words_list[0]
    last_word = words_list[-1]
else:
    first_word = ""
    last_word = ""

# Reversed sentence
reversed_sentence = sentence[::-1]

# Display results
print("\nOriginal:", original)
print("Characters (with spaces):", chars_with_spaces)
print("Characters (without spaces):", chars_without_spaces)
print("Words:", total_words)
print("UPPERCASE:", uppercase)
print("lowercase:", lowercase)
print("Title Case:", title_case)
print("First word:", first_word)
print("Last word:", last_word)
print("Reversed:", reversed_sentence)
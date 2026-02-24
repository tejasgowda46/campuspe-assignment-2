# Palindrome Checker Program (for words and numbers)

user_input = input("Enter word/number: ")

original = user_input
processed = user_input.lower()  # Ignore case for checking
reversed_value = processed[::-1]  # Reverse the processed string

# Display step-by-step verification
print("\nOriginal:", original)
print("Reversed:", original[::-1])

print("\nStep-by-step comparison:")
is_palindrome = True

for i in range(len(processed)):
    left_char = processed[i]
    right_char = reversed_value[i]
    print(f"Comparing '{left_char}' with '{right_char}'")
    if left_char != right_char:
        is_palindrome = False

# Display result
if is_palindrome:
    print("\nResult: PALINDROME")
else:
    print("\nResult: NOT PALINDROME")
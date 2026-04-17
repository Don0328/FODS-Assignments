#PROGRAM: Character Frequency Counter
# Counts how many times each character appears in a sentence
# (Spaces are ignored)
# # Function that counts characters in a sentence
def key_value(sentence):
    char_count = {}
    for char in sentence:
         # Skip spaces (we don't want to count them)
        if char == " ":
            continue  # Jump to next character

        # If this character is already in our dictionary
        if char in char_count:
            char_count[char] += 1  # Add 1 to its count
        else:
            char_count[char] = 1   # First time seeing it, set count to 1
            # Return the completed dictionary
    return char_count

# Ask user to type a sentence
sentence = input("Enter a sentence: ")

# Call the function
result = key_value(sentence)

# Print each character and its count
print("\nCharacter Frequencies:")
for char, count in result.items():
    print(f"  '{char}' : {count}")
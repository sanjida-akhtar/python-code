# Input a letter
alphabet = input("Enter a letter: ")

# Check if it's a vowel or consonant

if alphabet in ("a", "e", "i", "o", "u"):
    print(f"{alphabet} is a vowel.")
else:
    print(f"{alphabet} is a consonant.")
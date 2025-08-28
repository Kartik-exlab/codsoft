import random
import string

def generate_password(length):
    # Define character sets
    letters = string.ascii_letters  # A-Z, a-z
    digits = string.digits          # 0-9
    symbols = string.punctuation    # Special characters

    # Combine all characters
    all_chars = letters + digits + symbols

    # Ensure at least one character from each category
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest with random choices
    password += random.choices(all_chars, k=length - 3)

    # Shuffle to avoid predictable pattern
    random.shuffle(password)

    return "".join(password)

# Main program
try:
    length = int(input("Enter desired password length: "))
    if length < 4:
        print("Password length should be at least 4 for better security.")
    else:
        pwd = generate_password(length)
        print("Generated Password:", pwd)
except ValueError:
    print("Please enter a valid number!")
#Random Password Generator
import random
import string
import sys

# Define the character sets
# string.ascii_letters includes both lowercase and uppercase letters
LETTERS = string.ascii_letters
NUMBERS = string.digits
SPECIAL_CHARS = string.punctuation
ALL_CHARS = LETTERS + NUMBERS + SPECIAL_CHARS

def generate_password(length=12):
    """
    Generates a secure, random password of a specified length.
    
    The password is guaranteed to contain at least one letter, one number, 
    and one special character.
    
    :param length: The desired length of the password (default is 12).
    :return: The generated password as a string.
    """
    if length < 3:
        print("Error: Password length must be at least 3 to include one of each character type.")
        # Return an empty string or raise an exception
        return ""

    # 1. Guarantee at least one of each character type
    password_list = [
        random.choice(LETTERS),
        random.choice(NUMBERS),
        random.choice(SPECIAL_CHARS)
    ]

    # 2. Fill the rest of the length with random characters from the full set
    # The remaining length is (length - 3) since we already added 3 mandatory characters
    remaining_length = length - len(password_list)
    
    for _ in range(remaining_length):
        password_list.append(random.choice(ALL_CHARS))

    # 3. Shuffle the list to ensure the mandatory characters are not always at the beginning
    random.shuffle(password_list)

    # 4. Join the list into a single string and return
    return "".join(password_list)

# Main execution block for running in the terminal
if __name__ == "__main__":
    
    # Set a default length
    default_length = 16
    
    # Try to read the desired length from command line arguments
    try:
        # Check if a length argument was provided (it would be the second argument, index 1)
        if len(sys.argv) > 1:
            default_length = int(sys.argv[1])
            if default_length < 3:
                print("Length must be 3 or greater. Using default length of 16.")
                default_length = 16
                
    except ValueError:
        print("Invalid length provided. Using default length of 16.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}. Using default length of 16.")

    # Generate and print the final password
    final_password = generate_password(default_length)
    
    if final_password:
        print("-" * 40)
        print(f"Generated Password (Length: {default_length}):")
        print(final_password)
        print("-" * 40)
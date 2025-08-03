import random
import string

def generate_random_alphanumeric_string(length):
    """
    Generate a random string consisting only of letters and digits.

    :param length: Length of the random string to generate.
    :return: Randomly generated alphanumeric string.
    """
    # Define the pool of characters: letters and digits
    characters = string.ascii_letters + string.digits
    # Generate a random string of the specified length from the pool
    return ''.join(random.choices(characters, k=length))

def main():
    while True:
        try:
            # Prompt the user for the desired length of the random string
            length = int(input("Enter the desired length of the random alphanumeric string: "))
            if length < 0:
                raise ValueError("Length must be a non-negative integer.")
            break
        except ValueError as e:
            print(f"Invalid input: {e}. Please enter a valid non-negative integer.")

    # Generate the random alphanumeric string
    random_string = generate_random_alphanumeric_string(length)
    # Print the generated string to the terminal
    print(f"\nGenerated random alphanumeric string of length {length}:\n{random_string}")

if __name__ == "__main__":
    main()


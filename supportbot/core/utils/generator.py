import random
import string

def generate_random_string(length, characters=string.ascii_letters + string.digits):
    """
    Generates a random string of a specified length.

    Args:
        length (int): The desired length of the random string.
        characters (str): The pool of characters to choose from.
                          Defaults to alphanumeric characters (letters and digits).

    Returns:
        str: The generated random string.
    """
    return ''.join(random.choice(characters) for _ in range(length))


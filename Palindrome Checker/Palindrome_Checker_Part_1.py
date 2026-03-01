# Palindrome Checker

def palindrome_checker(input_value):
    '''
    This function checks if the input value is a palindrome.

    Usage: palindrome_checker(input_value)

    Expected outputs: True if palindrome, False is not palindrome
    '''
    input_value = str(input_value).lower() # Converting to string if not already in order to use index operations
    if input_value == input_value[::-1]:
        return True
    else:
        return False
    


if __name__ == "__main__":
    user_input = input("Please enter the number, word, or phrase: ")
    if palindrome_checker(user_input):
        print(f"'{user_input}' is a palindrome")
    else:
        print(f"'{user_input}' is not a palindrome")
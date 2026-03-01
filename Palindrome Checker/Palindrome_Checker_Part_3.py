# Palindrome suggester

from Palindrome_Checker_Part_1 import palindrome_checker



def palindrome_suggester(input_value):
    '''
    This function suggests a palindrome similar to the input given.

    Usage: palindrome_suggester(input_value)

    Expected outputs: a palindrome similar to the input value
    '''

    input_value = str(input_value) # Converting to string if not already in order to use index operations
    for i in range(len(input_value)):
        section = input_value[i:]
        half_length = int(len(input_value)/2)
        if len(section) < half_length:
            half_input = input_value[:half_length]
            suggestion = half_input + half_input[::-1]
            return suggestion
        if section == section[::-1]:
            suggestion = input_value[i-1] + section + input_value[i-1]
            return suggestion

user_input = input("Please enter the number, word, or phrase: ")
if palindrome_checker(user_input):
    print(f"'{user_input}' is a palindrome")
else:
    suggested_palindrome = palindrome_suggester(user_input)
    print(f"'{user_input}' is not a palindrome, but '{suggested_palindrome}' is")








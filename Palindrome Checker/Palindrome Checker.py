# Palindrome Checker

def palindrome_checker(input_value):
    '''
    This function checks if the input value is a palindrome.

    Usage: palindrome_checker(input_value)

    Expected outputs: True if palindrome, False is not palindrome
    '''
    count = 0 
    for i in range(len(input_value)):
        if not input_value[count] == input_value[-1+count*-1]: # Comparing letters from the start and end of the input according to the count
            return False
            break
        count += 1
        if count == len(input_value):
            return True
            break

user_input = input("Please enter the number, word, or phrase: ")
if palindrome_checker(user_input):
    print(f"'{user_input}' is a palindrome")
else:
    print(print(f"'{user_input}' is not a palindrome"))
# Palindrome in Range Checker

from Palindrome_Checker_Part_1 import palindrome_checker



range_start = int(input("Please enter the first number in your range: "))
range_finish = int(input("Please enter the last number in your range: "))

palindrome_list = []
for i in range(range_start, range_finish+1):
    if palindrome_checker(i):
        palindrome_list.append(i)

print(f"The palindromes in range {range_start} - {range_finish} are: \n{palindrome_list}")

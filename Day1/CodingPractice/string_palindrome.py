# Check if a string is palindrome

str1 = input("Enter a string to check if it's palindrome: ")

if str1 == str1[::-1]:
    print("The string is palindrome")
else:
    print("The string is not palindrome")

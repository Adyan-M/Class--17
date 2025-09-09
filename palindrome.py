def is_palindrome(number):
    string = str(number)
    reversed_num = string[::-1]
    if reversed_num == string:
        return True
    else:
        return False
    
num = int(input("Enter your number:"))
if is_palindrome(num):
    print(f"{num} is palindrome")
else:
    print(f"{num} is not palindrome")
ch = input("Enter a character: ")

if len(ch) != 1 :
    print("Please enter a single character")
elif ch >= 'A' and ch <= 'Z':      #  OR  'A' <= ch <= 'Z':
    print("It is an uppercase character")
elif ch >= 'a' and ch <= 'z':
    print("It is a lowercase character")   
elif ch >= '0' and ch <= '9':
    print("It is a digit")
else :
    print("It is a special character")
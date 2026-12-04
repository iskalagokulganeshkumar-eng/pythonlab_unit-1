# string is a palindrame or not
s=input("Enter the string:")
if s==s[::-1]:
    print("palindrame")
else:
    print("Not a palindrame")
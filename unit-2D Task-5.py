# count vowels,consonants,digits and spaces
s=input("Enter a string: ")
vowels=consonants=digits=spaces=0
for ch in s:
    if ch.lower( )in "aeiou":
        vowels +=1
    elif ch.isalpha():
        consonants +=1
    elif ch.isdigit():
        digits +=1
    elif ch.isspace():
        spaces +=1
print("vowels:", vowels)
print("consonants:", consonants)
print("digits:", digits)
print("spaces:", spaces)
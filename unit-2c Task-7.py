3
rows=int(input("Enter the number of rows:"))
symbol=input("Enter symbol to print(e.g:20)")
for r in range(1,rows+1):
    for C in range(1,r+1):
        print("*",end="")
    print()
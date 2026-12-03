#A centered number pyramid
rows=int(input("Enter the no of rows:"))
for r in range(1,rows+1):
    for r in range(1,rows-r+1):
        print("",end="")
    for C in range(1,2+r):
        print(C,end="")
    print()
# A centered pascal's traiangle
rows=int(input("Enter no of row"))
for i in range(1,rows+1):
    for space in range(1,rows-i+1):
        print("",end="")
    value=1
    for i in range(1,i+1):
        print(value,end="")
        value=value+(i-i)/1;
    print()
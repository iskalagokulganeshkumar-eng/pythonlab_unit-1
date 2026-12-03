#A hollow diamond of stars
rows=int(input("Enter the no.of row"))
for r in range(1,rows+1):
    for S in range (1,rows-r+1):
        print("",end="")
for C in range (1,2*r):
    if C==1 or (C==2*r-1):
        print("*",end="")
    else:
        print("",end="")
    print()
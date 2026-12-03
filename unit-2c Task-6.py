#
rows=int(input("Enter grid size(rows&column):"))
for r in range(1,rows+1):
    for C in range(1,rows)+1:
        if r==1 or r==rows or C==1 or C==rows:
            print("*",end="")
    else:
        print("",end="")
    print()
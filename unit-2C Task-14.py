#played triangle with required number of rows
rows=int(input("Enter number of rowws:"))
num=1
for row_loop_var in (1,rows,1):
    for colum_loop_var in range(1,row_loop_var+1):
        print(num,end="")
        num+=1
    print()
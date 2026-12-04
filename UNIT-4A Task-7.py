# Create a dictionary containing numbers and their squares.
squares = {number: number ** 2 for number in range(1, 11)} 
print("Number and square:") 
for number, square in squares.items():   
    print(number, ":", square)
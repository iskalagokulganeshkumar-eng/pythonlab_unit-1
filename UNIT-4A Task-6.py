# Build squares from 1 to 10 and a list of even numbers.
squares = [number ** 2 for number in range(1, 11)] 
even_numbers = [number for number in range(1, 21) if number % 2 == 0] 
print("Squares from 1 to 10:", squares) 
print("Even numbers from 1 to 20:", even_numbers)
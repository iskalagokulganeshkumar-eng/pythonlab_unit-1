# Read a list index and handle ValueError and IndexError separately.
numbers = [10, 20, 30, 40, 50] 
try:
        
    index = int(input("Enter a list index (0-4): "))    
    print("Value:", numbers[index]) 
except ValueError:    
    print("Error: Please enter an integer.") 
except IndexError:    
    print("Error: Index is outside the list range.")
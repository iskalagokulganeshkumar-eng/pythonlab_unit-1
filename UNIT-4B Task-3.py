# Convert text to an integer, display its square, and always finish.
try:
    text = input("Enter an integer: ")    
    number = int(text) 
except ValueError:    
    print("Error: The entered text is not a valid integer.") 
else:    
    print("Square:", number ** 2) 
finally:    
    print("Program finished.")
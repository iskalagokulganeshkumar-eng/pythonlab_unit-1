# Catch ZeroDivisionError when dividing 10 by 0.
try:
    result = 10 / 0    
    print("Result:", result) 
except ZeroDivisionError:    
    print("Error: Cannot divide by zero.")
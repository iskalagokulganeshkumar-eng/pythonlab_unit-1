# Validate marks, decide Pass/Fail, and use a finally block. 
class InvalidMarksError(Exception):    
    pass 
try:    
    marks = float(input("Enter student marks (0-100): "))    
    if marks < 0 or marks > 100:        
        raise InvalidMarksError("Marks must be between 0 and 100.")    
    if marks >= 40:        
        print("Result: Pass")    
    else:        
        print("Result: Fail") 
except ValueError:    
    print("Error: Please enter marks as a number.") 
except InvalidMarksError as error:    
    print("Invalid marks:", error) 
finally:    
    print("Marks validation completed.")
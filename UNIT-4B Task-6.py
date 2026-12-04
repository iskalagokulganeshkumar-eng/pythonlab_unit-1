# Raise a custom exception if vehicle speed is outside 0-120 km/h.
class InvalidSpeedError(Exception):
    pass 
try:    
    speed = float(input("Enter vehicle speed (km/h): "))    
    if speed < 0 or speed > 120:        
        raise InvalidSpeedError("Speed must be between 0 and 120 km/h.")    
    print("Valid speed:", speed, "km/h") 
except ValueError:    
    print("Error: Please enter a numeric speed.") 
except InvalidSpeedError as error:    
    print("Invalid speed:", error)
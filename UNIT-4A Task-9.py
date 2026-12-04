# Store a student's name, marks, and grade in a dictionary. 
name = input("Enter student name: ") 
marks = float(input("Enter marks (0-100): ")) 
if marks < 0 or marks > 100:    
    print("Invalid marks. Enter marks between 0 and 100.") 
else:    
    if marks >= 90:        
        grade = "A"    
    elif marks >= 75:        
        grade = "B"    
    elif marks >= 60:        
        grade = "C"    
    elif marks >= 40:        
        grade = "D"    
    else:        
        grade = "F"    
        student = {"name": name, "marks": marks, "grade": grade}    
        print("\nStudent record:")    
        for key, value in student.items():       
            print(key.capitalize(), ":", value)
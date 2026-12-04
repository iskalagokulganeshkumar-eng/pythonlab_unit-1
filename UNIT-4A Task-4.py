# Store students in a nested dictionary and print their names and marks.
students = {
        "S101": {"name": "Akhil", "marks": 85},    
        "S102": {"name": "Ravi", "marks": 92},    
        "S103": {"name": "Priya", "marks": 78} 
        } 
for student_id, details in students.items():    
    print("Student ID:", student_id)    
    print("Name:", details["name"])    
    print("Marks:", details["marks"])    
    print()
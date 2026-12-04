# Sort a list of student dictionaries by marks.
students = [
        {"name": "Akhil", "marks": 85},    
        {"name": "Ravi", "marks": 92},    
        {"name": "Priya", "marks": 78},    
        {"name": "John", "marks": 88} ] 
ascending = sorted(students, key=lambda student: student["marks"]) 
descending = sorted(students, key=lambda student: student["marks"], reverse=True) 
print("Ascending order:") 
for student in ascending:    
    print(student) 
    print("\nDescending order:") 
    for student in descending:    
        print(student)
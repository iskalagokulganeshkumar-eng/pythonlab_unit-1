# Print keys, values, and key-value pairs using loops.
subject_marks = {
        "Python": 90,    
        "Mathematics": 85,    
        "English": 88 
        } 
print("Subjects (keys):") 
for subject in subject_marks:    
    print(subject) 
    print("\nMarks (values):") 
    for mark in subject_marks.values():    
        print(mark) 
        print("\nSubject and marks (items):") 
        for subject, mark in subject_marks.items():    
            print(subject, ":", mark)
# Read sample.txt and display its content.
# Keep sample.txt in the same folder as this Python file.
try:    
    with open("sample.txt", "r", encoding="utf-8") as file:        
        content = file.read()    
    print("File content:")    
    print(content) 
except FileNotFoundError:    
    print("Error: sample.txt was not found.")
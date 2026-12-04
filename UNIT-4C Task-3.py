# Count lines, words, and characters in a text file.
try:
    with open("sample.txt", "r", encoding="utf-8") as file:
        content = file.read()    
    line_count = len(content.splitlines())    
    word_count = len(content.split())    
    character_count = len(content)    
    print("Number of lines:", line_count)    
    print("Number of words:", word_count)    
    print("Number of characters:", character_count) 
except FileNotFoundError:    
    print("Error: sample.txt was not found.")
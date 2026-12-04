# Write a line of text to output.txt. 
text = input("Enter a line to write into the file: ") 
with open("output.txt", "w", encoding="utf-8") as file:    
    file.write(text + "\n") 
print("Text successfully written to output.txt.")
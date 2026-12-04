# Count how many times each word appears in a sentence. 
sentence = input("Enter a sentence: ").lower() 
words = sentence.split() 
frequency = {} 
for word in words:    
    frequency[word] = frequency.get(word, 0) + 1 
print("Word frequencies:") 
for word, count in frequency.items():    
    print(word, ":", count)
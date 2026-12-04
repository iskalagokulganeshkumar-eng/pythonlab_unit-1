# Merge two dictionaries with update() without changing the original.
first = {"name": "Akhil", "age": 19} 
second = {"course": "Python", "city": "Hyderabad"}
merged = first.copy()
merged.update(second) 
print("First dictionary:", first) 
print("Second dictionary:", second) 
print("Merged dictionary:", merged)
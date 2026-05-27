marks = {"lily": 43, "joe": 59, "susan": 78}
print(marks["lily"]) #Output: 43
print(marks["joe"]) #Output: 59
print(marks["susan"]) #Output: 78
marks["lily"] = 67 #we can update the value of a key in a dictionary by assigning a new value to it.

print(marks["lily"]) #Output: 67
marks["tom"] = 85 #we can add a new key-value pair to a dictionary
print(marks) #Output: {'lily': 67, 'joe': 59, 'susan': 78, 'tom': 85}
del marks["joe"] #we can delete a key-value pair from a dictionary using the del keyword
print(marks) #Output: {'lily': 67, 'susan': 78, 'tom': 85}
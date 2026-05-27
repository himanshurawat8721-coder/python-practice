marks = {"lily": 43, "joe": 59, "susan": 78}
# print(marks.keys()) #Output: dict_keys(['lily', 'joe', 'susan'])
# print(marks.values()) #Output: dict_values([43, 59, 78])
# print(marks.items()) #Output: dict_items([('lily', 43), ('joe', 59), ('susan', 78)])
# print(marks.get("lily")) #Output: 43
# print(marks.get("tom", "Not found")) #Output: Not found
marks.pop("lily")#Output: 43
print(marks) #Output: {'joe': 59, 'susan': 78}
# a = 5
# table = []
# for i in range(1, 11):
#     table.append(a * i)
# print(table)

#using list comprehension
a = 5
table = [a * i for i in range(1, 11)] #with the help of list comprehension we can create a list in a single line of code.
print(table)
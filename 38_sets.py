a = {1, 2, 3, 4, 5} #in sets we can store multiple values in a single variable.
print(a) #sets are unordered which means the elements of a set are not stored in a specific order.
print(type(a)) #Output: <class 'set'>, sets are defined using curly braces {}.
a.add(6) #we can add a single element to a set using the add() method.
print(a)
a.remove(3) #we can remove an element from a set using the remove() method.
print(a)
a.update([7, 8, 9]) #we can add multiple elements to a set using the update() method.
print(a)
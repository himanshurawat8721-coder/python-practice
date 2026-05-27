a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6, 7}

c = a.union(b) #we can find the union of two sets using the union() method, it will return a new set that contains all the elements of both sets.   
d = a.intersection(b) #we can find the intersection of two sets using the intersection() method, it will return a new set that contains only the elements that are present in both sets.
e = a.difference(b) #we can find the difference of two sets using the difference() method, it will return a new set that contains only the elements that are present in the first set but not in the second set.
f = a.symmetric_difference(b) #we can find the symmetric difference of two sets using the symmetric_difference() method, it will return a new set that contains only the elements that are present in either of the sets but not in both sets.
print(c) #Output: {1, 2, 3, 4, 5, 6, 7}
print(d) #Output: {3, 4, 5}
print(e) #Output: {1, 2}
print(f) #Output: {1, 2, 6, 7}
def myglobal():
    global x #this tells Python that we want to use the global variable x, not a local one.
    x=5
    print(x) # Output: 5, this will print the value of x which is now 5.

x=10 #now it can behave as a local variable, but since we have declared it as global in the function, it will modify the global variable x.
myglobal() # Output: 5
print(x) # Output: 5, because the global variable x was modified inside the function.

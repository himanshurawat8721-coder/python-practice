def my_function():
    x = 5 #it is a local variable, only accessible within this function.
    print(x)

my_function()  # Output: 5
x = 10 #it is a global variable, accessible throughout the entire program.
print(x)  # Output: 10
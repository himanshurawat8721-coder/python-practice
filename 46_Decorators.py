def my_decorator(func):
    def wrapper():
        print("namaste!!")
        func()
        print("aapse milkr acha laga")
    return wrapper
@my_decorator # this is a shortcut for implementing decorators insted of this we can write line no. 10
def name():
    print("mera naam himanshu h.")
#name = my_decorator(name)


name()
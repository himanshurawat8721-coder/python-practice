# # def add(a, b, c):
# #     d = a + b + c
# #     print(d)
# # add(1, 2, 3) #ye function ko call kiya gya h ab muje baar baar numbers likh kr add krne kee jaroorat nhi h hum seedhe seedhe iss function ka istemaal kr skte h.
# # add(10 , 20, 30)

# def greet(name):
#     s = "Hello " + name + ", welcome to python programming."
#     # print(s)
#     return s

# G = greet("Himanshu") #ye function ko call kiya gya h ab muje baar baar name likh kr greet krne kee jaroorat nhi h hum seedhe seedhe iss function ka istemaal kr skte h.
# print(G)


def add(a, b, c, plus=1):
    d = a + b + c + plus
    return d
s = add(1, 2, 3, plus=5) #it is a position arguement, or agar me plus kee jagah kuch nhi likhunga to 1 to plus hoga hee hoga kyuki humne function define kiya h vaha pr plus = 1 likha h or agar plus = 2 likhte to 2 plus hota ye optional hota h, agar me plus = 0 likhta to 0 plus hota,
print(s)


# def student(name, age):
#     print(f"Name: {name}, Your age is {age}")
# student("Himanshu", 19) #ye position argument h, isme humne name aur age ko position ke hisab se pass kiya h, agar me student(19, "Himanshu") likhta to name aur age ka position change ho jata aur output bhi galat aata, isliye position argument me humko position ka dhyan rakhna padta h

def student(name, age):
    return f"Name: {name}, Your age is {age}!"
student(name="Himanshu", age=19) #ye keyword argument h, isme humne name aur age ko keyword ke hisab se pass kiya h, isme humko position ka dhyan rakhne ki jaroorat nhi h, hum name aur age ko kisi bhi position pr pass kr skte h, isliye keyword argument me humko position ka dhyan rakhne ki jaroorat nhi h.
print(student(name="Himanshu", age=19))
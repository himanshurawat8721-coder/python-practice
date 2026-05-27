# def factorial(n):
#     if n == 0 or n == 1: #yeh base case h, jab n 0 ya 1 ho jata h to function return kar deta h, isme humko base case dena padta h taki infinite recursion na ho.
#         return n

#     return n * factorial(n-1) #yeh recursion h, isme humne function ke andar hi function ko call kiya h, isme humko base case dena padta h, jaha pr hum function ko call karna band kar dete h, yaha pr base case n == 0 hai, jab n 0 ho jata h to function return kar deta h aur uske baad ke calls ko execute karta h, isme humko dhyan rakhna padta h ki base case sahi ho taki infinite recursion na ho.
# print(factorial(3))


def ginti(n):
    if n == 0:
        return n 
    return n , ginti(n-1) #yeh recursion h, isme humne function ke andar hi function ko call kiya h, isme humko base case dena padta h, jaha pr hum function ko call karna band kar dete h, yaha pr base case n == 0 hai, jab n 0 ho jata h to function return kar deta h aur uske baad ke calls ko execute karta h, isme humko dhyan rakhna padta h ki base case sahi ho taki infinite recursion na ho.
print(ginti(5))
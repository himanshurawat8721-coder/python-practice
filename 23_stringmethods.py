# # name = "aB Devillears"
# # print(name.upper()) #yeh string ko uppercase me convert kr dega
# # print(name.lower()) #yeh string ko lowercase me convert kr dega
# # print(name.capitalize()) #yeh string ke first letter ko uppercase me convert kr dega aur baaki sab ko lowercase me convert kr dega
# # print(name.title()) #yeh string ke har word ke first letter ko uppercase me convert kr dega aur baaki sab ko lowercase me convert kr dega

# name = " Virat Kohli"
# print(name.swapcase()) #yeh string ke uppercase ko lowercase me convert kr dega aur lowercase ko uppercase me convert kr dega
# print(name.replace("o", "a")) #yeh string me o ko a se replace kr dega

# print(name.strip()) #yeh string ke start aur end me jo bhi space hoga usko remove kr dega
# print(name.lstrip()) #yeh string ke start me jo bhi space hoga usko remove kr dega
# print(name.rstrip()) #yeh string ke end me jo bhi space hoga usko remove kr dega

a = "my name is himanshu rawat and i am tall and i am a bad boy"
print(a.find("is")) #yeh string me is ka index return kr dega, agar is string me nahi hoga to -1 return kr dega
print(a.replace("i", "dd")) #yeh string me i ko dd se replace kr dega
print(a.count("a")) #yeh string me a ki count return kr dega
print(a.count("and")) #yeh string me and ki count return kr dega
print(a.startswith("my")) #yeh string me check krta h ki kya string my se start hota h ya nahi, agar hota h to True return kr dega, agar nahi hota h to False return kr dega
print(a.endswith("boy")) #yeh string me check krta h ki kya string boy se end hota h ya nahi, agar hota h to True return kr dega, agar nahi hota h to False return kr dega
print(a.isalpha()) #yeh string me check krta h ki kya string me sirf alphabets h ya nahi, agar hota h to True return kr dega, agar nahi hota h to False return kr dega


text = " Apple, Banana, Mango, Orange "
print(text.split(",")) #yeh string me comma ke basis pe string ko split kr dega aur ek list return kr dega
print(text.strip().split(",")) #yeh string ke start aur end me jo bhi space hoga usko remove kr dega aur comma ke basis pe string ko split kr dega aur ek list return kr dega

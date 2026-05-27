template = "Hey {}, your jersy number is {}"
n1 = "Himanshu"
a1 = 19
n2 = "virat"
a2 = 18
n3 = "salt"
a3 = 61
n4 = "rajat patidar"
a4 = 21

s1 = template.format(n1, a1)
s2 = template.format(n2, a2)
s3 = template.format(n3, a3)
s4 = template.format(n4, a4)

print(s1)
print(s2)
print(s3)
print(s4)

print(f"Hey {n1}, your jersy number is {a1}") #yeh f string h, isme hum directly variable ko string me use kr skte h, isme hum {} ke andar variable ka naam likhte h aur uske baad f lagate h string ke start me, isse humko string me variable ko use krne me asani hoti h aur code bhi clean lagta h
print(f"Hey {n2}, your jersy number is {a2}")   
print(f"Hey {n3}, your jersy number is {a3}")
print(f"Hey {n4}, your jersy number is {a4}")


age = int(input("Enter your age: "))
if age < 18:
    print("You can't drive.")
elif age == 18:
    print("You can drive with a learner's permit.")
elif  age > 18:
    print("You can drive with a full license.")
else:
    print("You can drive.")



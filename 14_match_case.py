a = int(input("Enter a lucky number between 1 and 10: "))

match a:
    case 1:
        print("You won a charger")
    case 2:
        print("You won a laptop")
    case 3:
        print("You won a phone")
    case _:
        print("better luck next time")
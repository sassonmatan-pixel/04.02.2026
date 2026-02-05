rating = int(input("enter a number: "))
match rating:
    case 5 | 4:
        print("vert good")
    case 3:
        print("good")
    case 2:
        print("needs improvement")
    case 1:
        print("really needs improvement")
    case _:
        print("not in range")
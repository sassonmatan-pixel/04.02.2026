''' Question 1 – Sound system (match-case)
In a sound system there are volume levels from 1–10

1 – very quiet
2 – quiet
3 – low
4 – low
5 – medium
6 – medium high
7 – loud
8 – very loud
9 and 10 – max volume
Tasks

Input an integer from the user (1–10)
Use match case to display the correct sound description
If the number is not between 1–10 print invalid volume
'''
volume = int(input("Enter a number for volume: "))
while True:
    match volume:
        case 1:
            print("The volume is very quiet")
            break
        case 2:
            print("The volume is quiet")
            break
        case 3 | 4:
            print("The volume is low")
            break
        case 5:
            print("The volume is medium")
            break
        case 6:
            print("The volume is medium high")
            break
        case 7:
            print("The volume is loud")
            break
        case 8:
            print("The volume is very loud")
            break
        case 9 | 10:
            print("The volume is max volume")
            break
        case _:
                print("volume is invalid")
                volume = int(input("Enter a number again: "))


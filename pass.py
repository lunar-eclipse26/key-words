n = int(input("enter a number: "))
for x in range(n+1):
    if x % 2 == 0:
        print("twist")
    elif x % 5 == 0:
        pass
    elif x % 7 == 0:
        print("FAILURE")
    elif x % 3 == 0:
        print("bzzzzz")
    else:
        print(x)
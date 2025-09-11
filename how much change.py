total = int(input("how much do you owe us in taxes: "))
payed = int(input("ok sir its time to pay ur debt pay here: "))
change = payed - total
due = total - payed
if payed > total:
    print("ok sir ur change is: ", change)
elif payed < total:
    print("sir pls pay ur remaining due amount of: ", due)
else:
    print("sir pls pay normally we only accept cash and card not apple pay")
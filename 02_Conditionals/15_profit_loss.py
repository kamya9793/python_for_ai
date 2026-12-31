cp = float(input("Enter the cost price: "))
sp = float(input("Enter the selling price: "))

if sp > cp:
    print("Profit of", sp - cp)
elif sp < cp:
    print("Loss of", cp - sp)
else:
    print("No profit, no loss")
x = int(input("Enter the total amount: "))
y = int(input("Enter the paid amount: "))

if y > x:
    print("The amount is overpaid")
elif y < x:
    print("The amount is underpaid")
else:
    print("The amount is paid")


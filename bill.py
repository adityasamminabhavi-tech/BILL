name = input ("Enter Customer Name: ")
item = input ("Enter Food Item: ").lower()
qty = int (input ("Enter Quantity: "))
if item == "pizza":
    price = 200
elif item == "burger":
    price = 100
else:
    price = 80
bill = price * qty
print ("\n Customer Name:", name)
print ("Food Item:", item)
print ("Quantity:", qty)
print ("Total Bill: Rs.", bill)

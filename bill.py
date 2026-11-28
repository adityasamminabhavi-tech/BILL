name = input ("Enter Customer Name: ")
item = input ("Enter Food Item: ").lower()
qty = int (input ("Enter Quantity: "))
if item == "pizza":
    price = 200
elif item == "burger":
    price = 100
elif item == "pasta":
    price = 80
bill = price * qty
discount = bill * 0.05
final_bill = bill - discount
print ("\n Customer Name:", name)
print ("Food Item:", item)
print ("Quantity:", qty)
print ("Bill Amount: Rs.", bill)
print ("Discount: Rs.", discount)
print ("Final Bill: Rs.", final_bill)


#Task 1 -A 
#a)Input and Variables 
customer_name=input("Enter customer name:" )
product_name=input("Enter product name:")
price_per_unit=float(input("Enter price per unit(KZT):"))
quantity=int(input("Enter quantity:"))
#b)
subtotal=price_per_unit *quantity

if subtotal>5000:
    discount=0.10 *subtotal
else:
    discount=0.0

total=subtotal-discount
#c
print("      SHOP RECEIPT")
print("-"*30)
print(f"Customer:{customer_name}  ")
print(f"Product:{product_name}")
print("Price per unit:",price_per_unit,"KZT")
print(f"Quantity:{quantity}")
print("-"*30)
print(f"Subtotal:{subtotal}KZT")
print(f"Discount:{discount} KZT")
print(f"Total:{total} KZT")
#d
print ("Discount applied:",subtotal>5000)
print ("Paid more than 300:",total>3000)





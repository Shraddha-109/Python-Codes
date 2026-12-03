p1 = float(input("Enter price of product 1: ")) 
q1 = int(input("Enter quantity of product 1: ")) 
p2 = float(input("Enter price of product 2: ")) 
q2 = int(input("Enter quantity of product 2: ")) 
p3 = float(input("Enter price of product 3: ")) 
q3 = int(input("Enter quantity of product 3: ")) 

subtotal = (p1 * q1) + (p2 * q2) + (p3 * q3) 

if subtotal >= 5000: 
    discount = subtotal * 10 / 100
else: 
    discount = 0 

taxable_amount = subtotal - discount 
gst = taxable_amount * 18 / 100 
final_amount = taxable_amount + gst 

print("Subtotal =", subtotal) 
print("Discount =", discount) 
print("GST =", gst) 
print("Final payable amount =", final_amount) 
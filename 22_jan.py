# Mocking vending machine (add to cart items, total the amount)
cart=[]
total=0
print("Select the number to add the product to cart :")
print("1 : Water Bottle - Rs.10")
print("2 : Tea - Rs.20")
print("E : Exit")


while True:
    print("Add items : ")
    choice = input("Enter you choice : ")
    if(choice == "1"):
        cart.append("Water Bottle")
    if(choice == "2"):
        cart.append("Water Bottle")
    
    ch = print("Do you want to add more items ? ")
    if(ch == "N"):
        break

for item in cart:
    if(item == "Water Bottle"):
        total = total + 10
    if(item == "Tea"):
        total = total + 20

print("Total Bill")
print(cart)
print("Amount : ",total)
    

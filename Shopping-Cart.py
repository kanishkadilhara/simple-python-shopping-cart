
# Initialize empty lists to store foods and their prices
foods=[]
prices=[]
total=0


# Start an infinite loop to get user input
while True:
    # Ask the user to enter a food name or 'Q' to quit
 food =input("Enter name of food to buy or enter Q to quit:")
 if food.upper() == "Q":
   break 
 else:
   price=float(input(f"Enter price of a {food}:"))

    # Add the food name to the foods list
   foods.append(food)
    
     # Add the price to the prices list
   prices.append(price)

print("-------YOUR SHOPPING CART-------")
print()

# Print all the foods in the cart
for food in foods:
    print(food)

for price in prices:
  total=total+price

 # Print the total cost formatted to 2 decimal places
print(f"Your total is: ${total:.2f}")     





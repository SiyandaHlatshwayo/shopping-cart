foods = []
prices = []
total = 0



  
while True:
      food =input("enter the type of food or quit ")
      if food.lower() == 'q':
          break
      else:
          price=float(input(f"enter the price of the {food}: R"))
          foods.append(food)
          prices.append(price)
      

print("....YOUR CART....")
  
for food in foods:
   print(food)

for price in prices:
    total += price
    
print(F"Your total is: R{total}")
         

    
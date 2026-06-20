Menu={
    "pasta":50,
    "pizza":100,
    "Burger":55,
    "coffee":25,
    

}
print(Menu)
print("WELCOME TO CAFE FOODOPHILE")
print("pasta:Rs 50\npizza:RS 100\nBurger:RS \ncoffee:RS 25")
order_total=0
item1=input("Enter the name of item you want to order= ")
if item1 in Menu:
    order_total+=Menu[item1]
    
    print("your item {item1} has been added to your order")
else:
    print("ordered item{item1} is not available yet")  
another_order=input("Do you want to add another order? (Yes/NO)")   
if another_order=="Yes":
    item2=input("Enter name of second item=")
    if item2 in Menu:
        order_total+=Menu[item2]
        print("item{item2} has been added to the order")
    else: 
        print("ordered item{item2} not available")   
print(f"the total amount of items to pay is{order_total}")        
     
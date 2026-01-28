import os 
def clear_terminal():
    """
    Docstring:
    
    دالة لمسح الشاشة
    
    """  
    
    os.system("cls" if os.name == "nt" else "clear")
    
def calculate_total_cost(quantity,price_per_item):

    return quantity * price_per_item
    
while True:
    clear_terminal()
    budget = float(input("enter your budget: "))
    item_name = input("enter your item you want to buy: ")
    quantity = int(int(input(f"how many {item_name}s do you want to buy? ")))
    price_per_item = float(input(f"enter the price per {item_name}: "))
    total_cost = calculate_total_cost(quantity,price_per_item)
    if total_cost > budget:
        print("warning ...")
    else:
        print("success ...")
        
    if input("do you want to continue? y/n ") != "y":
        break
    
    
    


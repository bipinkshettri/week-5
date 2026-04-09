def display_inventory_item(name, item_id, quantity, price_per_item):
    
    total_value = quantity * price_per_item
    
    
    print("Displaying Inventory Item:")
    print("-" * 26) 
    print(f"Item Name: {name}")
    print(f"Item ID: {item_id}")
    print(f"Quantity: {quantity}")
    print(f"Price per Item: ${price_per_item:.2f}")
    print(f"Total Value: ${total_value:.2f}")


display_inventory_item("Coffee", 1000, 60, 4.50)
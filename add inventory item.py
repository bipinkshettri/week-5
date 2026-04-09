item_id_counter = 1000

def add_inventory_item(name, quantity, price):
    global item_id_counter
    
    item = {
        "Item ID": item_id_counter,
        "Item Name": name,
        "Quantity": quantity,
        "Price per Item": price
    }
    
    item_id_counter += 1
    return item




new_item = add_inventory_item("Apple", 50, 0.75)

print("Item added successfully:")
print(f"Item ID: {new_item['Item ID']}")
print(f"Item Name: {new_item['Item Name']}")
print(f"Quantity: {new_item['Quantity']}")
print(f"Price per Item: ${new_item['Price per Item']:.2f}")


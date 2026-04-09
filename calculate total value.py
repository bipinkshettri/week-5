def add_inventory_item(name, quantity, price):
    
    return {
        "Item ID": 1, 
        "Item Name": name,
        "Quantity": quantity,
        "Price per Item": price
    }

def calculate_total_value():
    name = input("Item Name: ")
    quantity = int(input("Quantity: "))
    price = float(input("Price per Item: "))

    
    item = add_inventory_item(name, quantity, price)

    total_value = item["Quantity"] * item["Price per Item"]

    print("\nItem added successfully:")
    print(f"Item ID: {item['Item ID']}")
    print(f"Item Name: {item['Item Name']}")
    print(f"Quantity: {item['Quantity']}")
    print(f"Price per Item: ${item['Price per Item']:.2f}")

    print(f"\nTotal value of '{item['Item Name']}' is: ${total_value:.2f}")
    return total_value
calculate_total_value()
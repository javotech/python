# 1. Create a dictionary with 5 products as keys and their stock quantities as values
inventory = {
    "Laptop": 15,
    "Smartphone": 8,
    "Headphones": 25,
    "Tablet": 3,
    "Smartwatch": 12
}

print("1. Initial Inventory:")
print(inventory)
print(f"Total products in inventory: {len(inventory)}\n")

# 2. Add a new product and update the quantity of an existing one
# Add new product
inventory["Wireless Earbuds"] = 18
print("2. After adding 'Wireless Earbuds':")
print(f"   {inventory}")

# Update quantity of existing product (Tablet)
old_quantity = inventory["Tablet"]
inventory["Tablet"] = 7
print(f"   Updated Tablet quantity from {old_quantity} to {inventory['Tablet']}")
print(f"   Current inventory: {inventory}\n")

# 3. Write a function to return products with stock less than 10
def get_low_stock_products(inv_dict, threshold=10):
    """
    Returns products with stock quantity less than the specified threshold
    """
    low_stock = {product: quantity for product, quantity in inv_dict.items() 
                if quantity < threshold}
    return low_stock

print("3. Low Stock Products (less than 10):")
low_stock_items = get_low_stock_products(inventory)
if low_stock_items:
    for product, quantity in low_stock_items.items():
        print(f"   ⚠️  {product}: {quantity} units (LOW STOCK)")
else:
    print("   No low stock items")
print()

# Testing with different threshold
print("   Low Stock Products (less than 15):")
low_stock_custom = get_low_stock_products(inventory, 15)
for product, quantity in low_stock_custom.items():
    print(f"   📦 {product}: {quantity} units")

# 4. Delete a discontinued product and display the updated dictionary
print("\n4. Removing Discontinued Product:")
if "Headphones" in inventory:
    removed_product = inventory.pop("Headphones")
    print(f"   Removed 'Headphones' (was {removed_product} units)")
else:
    print("   Product 'Headphones' not found in inventory")

print(f"   Updated inventory: {inventory}")
print(f"   Total products now: {len(inventory)}\n")

# Alternative deletion method using del
# del inventory["Headphones"]  # This would throw KeyError if product doesn't exist

# 5. Use .items() to loop through and print each product with its quantity
print("5. Current Inventory (using .items()):")
print("   PRODUCT INVENTORY REPORT")
print("   " + "-" * 30)
total_units = 0

for product, quantity in inventory.items():
    total_units += quantity
    stock_status = "🔴 LOW STOCK" if quantity < 10 else "🟢 OK"
    print(f"   📋 {product:<20} | {quantity:>3} units | {stock_status}")

print("   " + "-" * 30)
print(f"   Total Products: {len(inventory)}")
print(f"   Total Units: {total_units}")

# Additional: Display inventory summary
print(f"\n📊 INVENTORY SUMMARY:")
print(f"   Products in stock: {list(inventory.keys())}")
print(f"   Average stock per product: {total_units/len(inventory):.1f} units")

# Check if any critical low stock (less than 5)
critical_stock = get_low_stock_products(inventory, 5)
if critical_stock:
    print(f"   🚨 CRITICAL STOCK: {list(critical_stock.keys())}")
else:
    print("   ✅ No critical stock issues")
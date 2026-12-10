# Create the nested dictionary using the SKUs as unique keys
product_catalog = {
    "SKU123": {
        "name": "Widget A",
        "price": 19.99,
        "quantity": 50
    },
    "SKU456": {
        "name": "Gadget B",
        "price": 34.95,
        "quantity": 25
    },
    "SKU789": {
        "name": "Gizmo C",
        "price": 9.99,
        "quantity": 100
    }
}

# Example SKU provided to look up
sku_to_find = "SKU123"

# Check if the SKU exists in the dictionary and print the formatted result
if sku_to_find in product_catalog:
    price = product_catalog[sku_to_find]["price"]
    print(f"The price of {product_catalog[sku_to_find]['name']} is ${price}")
else:
    print("SKU not found.")

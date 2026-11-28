customers = {
    "C101": {
        "name": "Rahul",
        "city": "Bangalore",
        "membership": "Gold",
        "price": 140000,
        "stock":10,
        "status":"discontinued"
    },

    "C102": {
        "name": "Priya",
        "city": "Chennai",
        "membership": "Silver",
        "price": 1700,
        "stock":14,
        "status":"discontinued"
    },

    "C103": {
        "name": "Arjun",
        "city": "Hyderabad",
        "membership": "Gold",
        "price": 140000,
        "stock":18
    },

    "C104": {
        "name": "Sneha",
        "city": "Bangalore",
        "membership": "Regular",
        "price": 999,
        "stock":28
    },

    "C105": {
        "name": "Kiran",
        "city": "Mysore",
        "membership": "Silver",
        "price": 1700,
        "stock":19,
        "status":"discontinued"
    }
}

# Create a simple Retail Store Inventory Management System using the given dictionaries.
print("Dictionary:",customers)

# Your program should allow you to:
# •  View product details.
print("Product Details:", customers["C101"])
print("Product Details:", customers["C102"])
print("Product Details:", customers["C103"])
print("Product Details:", customers["C104"])
print("Product Details:", customers["C105"])

# •  Add a new product.
customers["C106"] = {
    "name": "Mahesh",
    "city": "Pune",
    "membership": "Gold",
    "price":140000,
        "stock":14
}
print("New Added Product:", customers["C106"])

# •  Update product prices.
print("Product Prices:")
print("C101:", customers["C101"]["price"])
print("C102:", customers["C102"]["price"])
print("C103:", customers["C103"]["price"])
print("C104:", customers["C104"]["price"])
print("C105:", customers["C105"]["price"])

# •  Update stock quantities.
print("Product Quantity:")
customers["C101"]["stock"] = 18
print("C101:", customers["C101"]["stock"])

customers["C104"]["stock"] = 23
print("C104:", customers["C104"]["stock"])

# •  Remove discontinued products.
for product_id in list(customers.keys()):
    if customers[product_id].get("status") == "discontinued":
        del customers[product_id]
print("New Data", customers)

# •  Search for a product using its ID.
print("Searching for a product using its Product ID:")
p_id = input("Enter Product ID:")
if p_id in customers:
    print("Product found:", customers[p_id])
else:
    print("Product ID not found")

# •  Display low-stock products.
print("Low-stock Products:")
for product_id, product in customers.items():
    if product["stock"] < 20:
        print(product_id, product)
        
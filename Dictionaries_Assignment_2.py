inventory = {
    "P101": {
        "name": "Laptop",
        "category": "Electronics",
        "price": 55000,
        "stock": 10,
        "brand": "HP"
    },

    "P102": {
        "name": "Smartphone",
        "category": "Electronics",
        "price": 25000,
        "stock": 15,
        "brand": "Samsung"
    },

    "P103": {
        "name": "Office Chair",
        "category": "Furniture",
        "price": 4500,
        "stock": 8,
        "brand": "Green Soul"
    },

    "P104": {
        "name": "Keyboard",
        "category": "Accessories",
        "price": 1200,
        "stock": 25,
        "brand": "Logitech"
    },

    "P105": {
        "name": "Mouse",
        "category": "Accessories",
        "price": 700,
        "stock": 30,
        "brand": "Dell"
    },

    "P106": {
        "name": "Monitor",
        "category": "Electronics",
        "price": 12000,
        "stock": 6,
        "brand": "LG"
    },
    "P107": {
        "name": "Study Table",
        "category": "Furniture",
        "price": 6500,
        "stock": 5,
        "brand": "IKEA"
    },

    "P108": {
        "name": "Headphones",
        "category": "Accessories",
        "price": 1800,
        "stock": 0,
        "brand": "boAt"
    }
}
customers = {
    "C101": {
        "name": "Rahul",
        "city": "Bangalore",
        "membership": "Gold"
    },

    "C102": {
        "name": "Priya",
        "city": "Chennai",
        "membership": "Silver"
    },

    "C103": {
        "name": "Arjun",
        "city": "Hyderabad",
        "membership": "Gold"
    },

    "C104": {
        "name": "Sneha",
        "city": "Bangalore",
        "membership": "Regular"
    },

    "C105": {
        "name": "Kiran",
        "city": "Mysore",
        "membership": "Silver"
    }
}

# print("Dictionary:",inventory)

# 4. A customer wants to know the price of the Laptop. Access and display its price using the product ID P101.
print("Laptop Price:", inventory["P101"]["price"])

# 5. Display the name, brand, and stock quantity of the Smartphone.
print("Smartphone Name:",inventory["P102"]["name"])
print("Smartphone Stock Quantity:",inventory["P102"]["stock"])

# 6. The store manager wants to check whether product P109 exists. Use the get() method to access its information safely.
x = inventory.get("P109")
print("Check for P109:",x)

# 7. Display the category of product P106.
print("Product Category:",inventory["P106"]["category"])

# Part 3 – Adding and Updating Records
# 8. The store has purchased a new product:
# •  Product ID: P109
# •  Name: Printer
# •  Category: Electronics
# •  Price: 8500
# •  Stock: 7
# •  Brand: Canon

# Add this product to the inventory.
inventory["P109"] = {"name": "Printer", "category": "Electronics", "price": 8500,"stock": 7, "brand": "Canon"}
print("Inventory(new):",inventory)

# 9. The price of the Laptop has increased from ₹55,000 to ₹58,000. Update its price.
print("Laptop Price(Old):", inventory["P101"]["price"])
inventory["P101"]["price"] = 58000
print("Laptop Price(New):", inventory["P101"]["price"])

# 10. The store received 10 additional units of the Smartphone. Update its stock from 15 to 25.
print("Smartphone Stock(old):",inventory["P102"]["stock"])
inventory["P102"]["stock"] = 25
print("Smartphone Stock(new):",inventory["P102"]["stock"])

# 11. The store manager wants to add a warranty period of 2 years to the Laptop record. Add a new key named warranty.
inventory["P101"]["warranty"] = 2
print("Product Name:",inventory["P101"]["name"])
print("Product Warrenty:",inventory["P101"]["warranty"])

# 12. Add a new customer record:
# •  Customer ID: C106
# •  Name: Ananya
# •  City: Bangalore
# •  Membership: Gold
customers["C106"] = {"name": "Ananya", "city": "Bangalore", "membership": "Gold"}
print("Customers(new)",customers)

# Part 4 – Removing Records
# 13. Product P108 is discontinued. Remove it using pop().
inventory.pop("P108")
print("Inventory(modified):",inventory)

# 14. Remove the last inserted product from the inventory using popitem().
inventory.popitem()
print("Inventory(last product removed)",inventory)

# 15. Customer C105 has closed their account. Delete the customer record using del.
del customers["C105"]
print("Customers(new)",customers)

# 16. Create a temporary dictionary containing two products. Remove the entire contents of that temporary dictionary using clear().
dict_temp = {
   "cust_1" : {"name":"Akash", "city":"Bangalore", "age":"26"},
   "cust_2" : {"name":"Prithvi", "city":"Hyderabad", "age":"21"}
}
print("Temporary Dictionary:",dict_temp)
dict_temp.clear()
print("Temporary Dictionary:",dict_temp)

# Part 5 – Dictionary Methods
# 17. Display all product IDs using keys().
x =inventory.keys()
print("Product IDs:",x)

# 18. Display all customer IDs using keys().
y = customers.keys()
print("Customer IDs:",y)

# 19. Display the complete details of all products using items().
x= inventory.items()
print("Items:",x)

# 20. Display all product details using values().
for x in inventory.values():
  print("Using 'values' method:",x)


# 21. Create a copy of the inventory using copy(). Update the copied inventory and check whether the original inventory changes.
copy = inventory.copy()
print("Copy of inventory:",copy)

# 22. Add the following information to store_info using update():
# •  Working_Hours: 9 AM to 9 PM
# •  GST_Registered: Yes

# Part 6 – Membership Operators
# 23. Check whether product ID P103 exists in the inventory using in.
print("P103 Exists:", "P103" in inventory)

# 24. Check whether product ID P110 does not exist using not in.
print("P110 Doesn't Exist:", "P110" not in inventory)

# 25. Check whether the product category Electronics exists among the inventory records.
print("Category Existance (Electronics):","Electronics" not in inventory)

# Part 7 – Looping Through Dictionaries
# 26. Display all product IDs using a for loop.
for x in inventory:
  print("All Product IDs:",x)

# 27. Display all product names using a for loop.
for x in inventory:
  print("Product Names:",inventory[x]["name"])

# for product_id, product_details in inventory.items():
for product_id, product_details in inventory.items():
    print("Product ID:", product_id)
    print("Product Name:", product_details["name"])
    print("Product Price:", product_details["price"])

# 29. The manager wants to identify products with fewer than 10 units in stock. Display their names and stock quantities.
for product_details in inventory.values():
    if product_details["stock"] < 10:
        print("Low Stock Products:",product_details["name"],":",product_details["stock"])

# 30. Display all customers whose membership is Gold.
for customer_id, customer_details in customers.items():
    if customer_details.get("membership") == "Gold":
        print("Gold Membership:", customer_id, customer_details["name"])

# Part 8 – Nested Dictionaries
# 31. Access and display Rahul's city from the customer dictionary.
print("Rahul's City:", customers["C101"]["city"])

# 32. Access and display the brand of the Monitor.
print("Monitor Brand:", inventory["P106"]["brand"])

# 33. Update Priya's membership from Silver to Gold.
print("Membership(old):", customers["C102"]["membership"])
customers["C102"]["membership"] = "Gold"
print("Membership(new):", customers["C102"]["membership"])

# 34. Add a new key named email to Arjun's customer record.
x = customers["C103"]
x = customers["C103"]["email"] = "arjun123@gmail.com"
print("Arjun's E-mail ID:",customers["C103"]["email"])

# 35. Display the complete details of customer C103.
print("Arjun's Details",customers["C103"])


# PART - 9
# 36. Create a dictionary named new_product with the following details:
# new_product = {
#     "name": "Webcam",
#     "price": 2500
# }

new_product = {"name":"webcam", "price":2500}
print("New Dict. :",new_product)

# 37. Unpack the dictionary into two variables and display the product name and price.
name, price = new_product.values()
print("Product Name:",name)
print("Price:",price)

# 38. Create another dictionary containing:
# •  stock: 12
# •  brand: Logitech

new_dict2 = {"Brand":"Logitech", "Stock":12}
print("New Dict. 2:",new_dict2)

# Merge the two dictionaries using dictionary unpacking ().
new_product = {"name":"webcam", "price":2500}
new_dict2 = {"Brand":"Logitech", "Stock":12}

merged_dict = {**new_product, **new_dict2}
print("Merged Dictionary: ",merged_dict)

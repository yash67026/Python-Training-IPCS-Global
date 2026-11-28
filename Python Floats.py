# Float Operator
price = 250.50
print(price)
print(type(price))



price_1 = 150.50
quantity = 3

total = price_1 * quantity
print("Total Price:", total)

# 1. Create a variable `product_price` with value 499.99.
product_price = 499.99
print("The product price is:",product_price)
print(type(product_price))

# 2. Create a variable `discount` with value 50.50.
discount = 50.50
print("The discount is:",discount)
print(type(discount))

# 3. Calculate the final price after discount. (discount in %)
discount_price = product_price * discount / 100
final_price = product_price - discount_price
print("The Final Price is:", final_price)

# 3.1 . Calculate the final price after discount. (discount in amount)
final_price = product_price - discount
print("The Final Price is:", final_price)

# 4.  Create two float variables and calculate their average.
x = float(input("Enter First Variable:"))
y = float(input("Enter Second Variable:"))
avg = (x + y)/2
print("Average of two float variables:",avg)

# 5.  Convert the integer 250 into a float
x = 250
print("Given value is", type(x), ":",x)
y = float(x)
print("Integer to Float is now", type(y),":" ,y)

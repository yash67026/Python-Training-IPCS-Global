# TUPLE (tuple): A tuple stores multiple values. It is ordered and immutable (cannot be changed after creation).

#Example 1:
student = ("Rahul", 21, "Bangalore")

print(student)
print(student[0])
print(student[1])

#Example 2
employee = ("Arun", 25, "Developer")

print("Name:", employee[0])
print("Age:", employee[1])
print("Role:", employee[2])
print("Total Elements:", len(employee))

# 1. Create a tuple containing five city names.
cities = ("Bangalore", "Chennai", "Hyderabad", "Kolkata", "Delhi")
print("Cities:",cities)

# 2. Display the first and last elements.
print("First City:",cities[0])
print("Last City:", cities[4])

# 3. Find the total number of elements using `len()`.
print("Total Cities:", len(cities))

# 4. Check whether `"Bangalore"` exists in the tuple.
print("Bangalore Present...?",)
print('Bangalore' in cities)

# 5. Create a tuple containing employee name, age, department and salary.
data = ["Yashwanth H", 23, "Electronics and Telecommunication Engineering", "31000/-"]
print("Name:",data[0])
print("Age:",data[1])
print("Department:",data[2])
print("Salary:",data[3])


print(tuple(x for x in range(5)))
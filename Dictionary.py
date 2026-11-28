# DICTIONARY (dict): A dictionary stores information in key-value pairs.
# Example 1
student = {
    "name": "Rahul",
    "age": 21,
    "city": "Bangalore"
}

print(student)
print(student["name"])
print(student["age"])

# Example 2:
employee = {
    "name": "Arun",
    "salary": 25000
}

employee["department"] = "IT"
employee["salary"] = 30000

print(employee)

# 1. Create an employee dictionary with name, age, department and salary.
employee = {"Name": "Yashu", "Age": 23, "Department":"Electronics and Telecommunication Engineering", "Salary":31000}
print("1. Employee Details",employee)

# 2. Display the employee's name and salary.
print("2. Name:",employee["Name"])
print("   Salary:",employee["Salary"])

# 3. Add a new key `"experience"` with value 2.
employee["Experience"] = 2
print("3. New Parameter Added:",employee)

# 4. Update the employee's salary to 35000.
employee = {"Name": "Yashu", "Age": 23, "Department":"Electronics and Telecommunication Engineering", "Salary":31000}
print("4. Employee Details (Old):",employee)
employee = {"Name": "Yashu", "Age": 23, "Department":"Electronics and Telecommunication Engineering", "Salary":35000}
print("   Employee Details (New):",employee)

# 5. Remove the `"department"` key from the dictionary.
employee = {"Name": "Yashu", "Age": 23, "Department":"Electronics and Telecommunication Engineering", "Salary":35000}
print("5. With Department:",employee)
employee = {"Name": "Yashu", "Age": 23, "Salary":35000}
print("   Without Department:",employee)

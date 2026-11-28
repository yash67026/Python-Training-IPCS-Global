# Topic: Seven Categories of Python Operators

# Dataset: ***Employee Performance***

employees = [
    {"name": "Aarav", "age": 24, "salary": 30000, "present": 25, "tasks": 45, "department": "Python"},
    {"name": "Diya", "age": 26, "salary": 35000, "present": 22, "tasks": 38, "department": "Data_Analytics"},
    {"name": "Rohan", "age": 23, "salary": 28000, "present": 26, "tasks": 50, "department": "Python"},
    {"name": "Ananya", "age": 28, "salary": 42000, "present": 24, "tasks": 48, "department": "Data_Science"},
    {"name": "Karan", "age": 25, "salary": 32000, "present": 20, "tasks": 30, "department": "Python"},
    {"name": "Meera", "age": 27, "salary": 38000, "present": 25, "tasks": 46, "department": "Data_Analytics"},
    {"name": "Arjun", "age": 29, "salary": 45000, "present": 26, "tasks": 55, "department": "Data_Science"},
    {"name": "Priya", "age": 22, "salary": 27000, "present": 23, "tasks": 35, "department": "Python"},
    {"name": "Vikram", "age": 30, "salary": 50000, "present": 21, "tasks": 42, "department": "Data_Analytics"},
    {"name": "Neha", "age": 24, "salary": 33000, "present": 26, "tasks": 48, "department": "Data_Science"}
]

# 1. Calculate Annual Salary

salary1 = 30000
annual_salary1 = salary1 * 12
print("Annual Salary  of Aarav:",annual_salary1)

salary2 = 35000
annual_salary2 = salary2 * 12
print("Annual Salary  of Diya:",annual_salary2)

salary3 = 28000
annual_salary3 = salary3 * 12
print("Annual Salary  of Rohan:",annual_salary3)

salary4 = 42000
annual_salary4 = salary4 * 12
print("Annual Salary  of Ananya:",annual_salary4)

salary5 = 32000
annual_salary5 = salary5 * 12
print("Annual Salary  of Karan:",annual_salary5)

salary6 = 38000
annual_salary6 = salary6 * 12
print("Annual Salary  of Meera:", annual_salary6)

salary7 = 45000
annual_salary7 = salary7 * 12
print("Annual Salary  of Arjun:", annual_salary7)

salary8 = 27000
annual_salary8 = salary6 * 12
print("Annual Salary  of Priya:", annual_salary8)

salary9 = 50000
annual_salary9 = salary9 * 12
print("Annual Salary  of Vikram:", annual_salary9)

salary10 = 33000
annual_salary10 = salary10 * 12
print("Annual Salary  of Neha:", annual_salary10)


# 2. Calculate Remaining Working Days*
'''working_days = 26
present_days = 25
remaining_days = working_days - present_days
print("Remaining Days:", remaining_days)'''

working_days = 26
emp1present_days = 25
remaining_days = working_days - emp1present_days
print("Remaining Days of Aarav:", remaining_days)

working_days = 26
emp2present_days = 25
remaining_days = working_days - emp2present_days
print("Remaining Days of Diya:", remaining_days)

working_days = 26
emp3present_days = 26
remaining_days = working_days - emp3present_days
print("Remaining Days of Rohan:", remaining_days)

working_days = 26
emp4present_days = 24
remaining_days = working_days - emp4present_days
print("Remaining Days of Ananya:", remaining_days)

working_days = 26
emp5present_days = 20
remaining_days = working_days - emp5present_days
print("Remaining Days of Karan:", remaining_days)

working_days = 26
emp6present_days = 25
remaining_days = working_days - emp6present_days
print("Remaining Days of Meera:", remaining_days)

working_days = 26
emp7present_days = 26
remaining_days = working_days - emp7present_days
print("Remaining Days of Arjun:", remaining_days)

working_days = 26
emp8present_days = 23
remaining_days = working_days - emp8present_days
print("Remaining Days of Priya:", remaining_days)

working_days = 26
emp9present_days = 21
remaining_days = working_days - emp9present_days
print("Remaining Days of Vikram:", remaining_days)

working_days = 26
emp10present_days = 26
remaining_days = working_days - emp10present_days
print("Remaining Days of Neha:", remaining_days)


#  2. ASSIGNMENT OPERATORS
# Example 1: Assign and Update Salary
#salary = 30000
#salary += 5000
#print("Updated Salary:", salary)

salary1 += 5000
print("Updated Salary of Aarav:", salary1)

salary2 += 5000
print("Updated Salary of Diya:", salary2)

salary3 += 5000
print("Updated Salary of Rohan:", salary3)

salary4 += 5000
print("Updated Salary of Ananya:", salary4)

salary5 += 5000
print("Updated Salary of Karan:", salary5)

salary6 += 5000
print("Updated Salary of Meera:", salary6)

salary7 += 5000
print("Updated Salary of Arjun:", salary7)

salary8 += 5000
print("Updated Salary  of Priya:", salary8)

salary9 += 5000
print("Updated Salary of Vikram:", salary9)

salary10 += 5000
print("Updated Salary of Neha:", salary10)


a = 10
b = 5

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
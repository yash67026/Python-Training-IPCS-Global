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


# How to access the data.??

# 1.Access the first employee:
# print(employees[0])

# 2.Access Aarav's salary:
# print(employees[0]["salary"])

# 3.Access Arjun's department:
# print(employees[6]["department"])

# Employee 1 – Aarav
name1 = "Aarav"
age1 = 24
salary1 = 30000
present1 = 25
tasks1 = 45
department1 = "Python"

# Employee 2 – Diya
name2 = "Diya"
age2 = 26
salary2 = 35000
present2 = 22
tasks2 = 38
department2 = "Data_Analytics"

# Employee 3 – Rohan
name3 = "Rohan"
age3 = 23
salary3 = 38000
present3 = 26
tasks3 = 50
department3 = "Python"

# Employee 4 – Ananya
name2 = "Ananya"
age4 = 28
salary4 = 42000
present4 = 24
tasks4 = 48
department4 = "Data_Science"

# Employee 5 – Karan
name5 = "Karan"
age5 = 25
salary5 = 32000
present5 = 20
tasks5 = 30
department5 = "Python"

# Employee 6 – Meera
name6 = "Meera"
age6 = 27
salary6 = 38000
present6 = 25
tasks6 = 46
department6 = "Data_Analytics"


# Employee 7 - Arjun
name7 = "Arjun"
age7 = 29
salary7 = 45000
present7 = 26
tasks7 = 55
department7 = "Data_Science"

# Employee 8 – Priya
name8 = "Priya"
age8 = 22
salary8 = 27000
present8 = 23
tasks8 = 35
department8 = "Python"

# Employee 9 - Vikram
name9 = "Vikram"
age9 = 30
salary9 = 50000
present9 = 21
tasks9 = 42
department9 = "Data_Analytics"

# Employee 10 - Neha
name10 = "Neha"
age10 = 24
salary10 = 33000
present10 = 26
tasks10 = 48
department10 = "Data_Science"

### Q1. Arithmetic Operators – Salary & Performance Calculator
# A company wants to calculate employee compensation based on performance.
#Using Aarav's details:

# 1. Calculate his annual salary.
annual_sal1 = salary1 * 12
print("Aarav's Anual Salary:",annual_sal1)

# 2. Calculate a 15% annual bonus based on his annual salary.
bonus = annual_sal1 * 0.15
print("Aarav's Annual Bonus:",bonus)

# 3. Calculate his total annual income (salary + bonus).
annual_inc = (annual_sal1 + bonus)
print("Annual Total Income (Salary + Bonus):",annual_inc)

# 4. Calculate his salary after a 7% deduction.
deduct_amt = salary1 - (salary1 * 0.07)
print("Monthly Salary after a 7% Deduction",deduct_amt)

# 5. Calculate his average daily salary using 26 working days.
more_days = (int(salary1) / 26)
print("Aarav's average daily salary using 26 working days:",more_days)

# 6. Find the quotient and remainder when his annual bonus is divided by 12.
quotient = int(annual_sal1 / 12)
rem = int(annual_sal1 % 12)
print("Quotient when salary is divided by 12:",quotient)
print("Remainder when salary is divided by 12:",rem)

# 7. Write one expression that calculates his annual salary after a 10% increment and then adds a fixed bonus of ₹5,000.
increment_amt = (salary1 * 0.1)
increment_sal = ((increment_amt + salary1) * 12)
add_fixed_bonus = (increment_sal + 5000)
print("Aarav's Annual Salary:",add_fixed_bonus)

# Assignment Operators – Employee Salary Modification: An employee receives multiple salary adjustments.
# Starting with:
salary = 30000  # (given)

# Perform the following operations in sequence:

# 1. Increase salary by 15%.

inc_sal = salary + (salary * 0.15)
print("Salary increased by 15% :",inc_sal)

# 2. Add a fixed allowance of ₹3,000.
fxd_alwnc = (int(inc_sal) + 3000)
print("Adding a fixed allowance of ₹3,000:",fxd_alwnc)

# 3. Deduct 5% from the updated salary.
updt_slry = fxd_alwnc - (fxd_alwnc * 0.05)
print("Updated Salary:",updt_slry)

# 4. Divide the final salary by 2.
divided_sal = (int(updt_slry) / 2)
print("Dividing the final salary by 2:",divided_sal)

# 5. Find the remainder when the final salary is divided by 7.
rem_val = (divided_sal / 7)
print("Final salary when divided by 7:",rem_val)


### Q3. Comparison & Logical Operators(+=, *=, -=, /=, and %=) – Employee Eligibility System

'''A company has the following eligibility rules:

Rule A : Promotion Eligibility
An employee must:
- Be at least 25 years old.
- Have a salary greater than ₹30,000.
- Complete at least 40 tasks.

Rule B : Performance Recognition
An employee qualifies if:
- Attendance is at least 24 days AND tasks are at least 45.
- OR salary is greater than ₹40,000.

Rule C : Special Review
An employee must be between 22 and 30 years old, inclusive, but must NOT belong to the Python department.'''

# Tasks:
#1. Check all three rules for Aarav.
if (age1 > 25) and (salary1 > 30000) and (tasks1 > 40) and (present1 >= 24) and (tasks1 > 45) or (salary1 > 40000):
    print("Aarav is Eligible")
else:
    print("Aarav is Not Eligible")

# 2. Check all three rules for Diya.
if (age2 > 25) and (salary2 > 30000) and (tasks2 > 40) and (present2 >= 24) and (tasks2 > 45) or (salary2 > 40000):
    print("Diya is Eligible")
else:
    print("Diya is Not Eligible")

# 3. Check all three rules for Arjun.
if (age7 > 25) and (salary7 > 30000) and (tasks7 > 40) and (present7 >= 24) and (tasks7 > 45) or (salary7 > 40000):
    print("Arjun is Eligible")
else:
    print("Arjum is Not Eligible")

'''# 4. Display the Boolean result (True or False) for each rule.
name = input("Enter the Name:")
age = int(input("Enter Age:"))
salary = int(input("Enter Salary:"))
tasks = int(input("Enter Tasks:"))
present = int(input("Enter Attendence:"))

print("Age:",age > 25)
print("Salary:",salary > 30000)
print("Tasks:",tasks > 40)
print("Attendence:",present > 24)

if (age > 25) and (salary > 30000) and (tasks > 40) and (present > 24) and (tasks > 45) or (salary > 40000):
    print(name,"is Eligible") and print(True)
else:
    print(name,"is Not Eligible")'''

# 5. Write the conditions using comparison and logical operators without using if-else.

age = int(input("Enter Age:"))
salary = int(input("Enter Salary:"))
tasks = int(input("Enter Tasks:"))
present = int(input("Enter Attendence:"))
name = input("Enter the Name:")

print("Age:",age > 25, "  ", "Salary:",salary > 30000,"  ","Tasks:",tasks > 40,"  ", "Attendence:",present > 24,"  ","Tasks:",tasks > 45 ,"  ","Salary:",salary > 40000)

aage = 25
ssalary = 30000
ttasks = 40
ppresent = 24
ttasks = 45
ssalary2 = 40000

eligible = (age > 25) and (salary > 30000) and (tasks > 45) and (present > 24) or (salary > 40000)
print(name, "is Eligible:", eligible)

# Q4. Identity and Membership Operators
#1. Create a list of departments: Python, Data_Analytics and Data_Science.
the_departments = ["Python", "Data_Analytics", "Data_Science"]
print(list(the_departments))

# 1. Check whether each employee's department exists in the list using in.

print("Aarav:", employees[0]["department"] in the_departments)
print("Diya:", employees[1]["department"] in the_departments)
print("Rohan:", employees[2]["department"] in the_departments)
print("Ananya:", employees[3]["department"] in the_departments)
print("Karan:", employees[4]["department"] in the_departments)
print("Meera:", employees[5]["department"] in the_departments)
print("Arjun:", employees[6]["department"] in the_departments)
print("Priya:", employees[7]["department"] in the_departments)
print("Vikram:", employees[8]["department"] in the_departments)
print("Neha:", employees[9]["department"] in the_departments)

#2. Check whether Java does not exist using not in.

the_departments = ["Python", "Data_Analytics", "Data_Science"]

print("Java check for Aarav:", "Java" not in employees[0]["department"])
print("Java check for Diya:", "Java" not in employees[1]["department"])
print("Java check for Rohan:", "Java" not in employees[2]["department"])
print("Java check for Ananya:", "Java" not in employees[3]["department"])
print("Java check for Karan:", "Java" not in employees[4]["department"])
print("Java check for Meera:", "Java" not in employees[5]["department"])
print("Java check for Arjun:", "Java" not in employees[6]["department"])
print("Java check for Priya:", "Java" not in employees[7]["department"])
print("Java check for Vikram:", "Java" not in employees[8]["department"])
print("Java check for Neha:", "Java" not in employees[9]["department"])

# 3. Create two variables referring to the same list and check them using is.

the_departments = ["Python", "Data_Analytics", "Data_Science"]
the_departments2 = ["Python", "Data_Analytics", "Data_Science"]

print(the_departments == the_departments2)
print(the_departments is the_departments2)

# 4. Explain the difference between is and ==.
print("Difference b/w a == b: The contents of both lists are equal.")
print("Difference b/w a is b: They might have same contents but belong to different lists.")



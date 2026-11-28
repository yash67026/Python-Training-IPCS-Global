# A company stores employee details together in a nested list. Create the following nested list:
employee_records = [
     ["Aarav", "Python", 30000],
     ["Diya", "Java", 35000],
     ["Rohan", "Python", 28000],
     ["Ananya", "Data Science", 42000],
     ["Karan", "Java", 32000]
 ]

# 1. Display the complete first employee record.
print("Complete First Employee Record:")
print("Employee Name:",employee_records[0][0])
print("Employee Dept:",employee_records[0][1])
print("Employee Salary:",employee_records[0][2])

# 2. Display the name of the second employee.
print("Employee 2 name:",employee_records[1][0])

# 3. Display the department of the third employee.
print("Employee 3 Dept:",employee_records[2][1])

# 4. Display the salary of the fourth employee.
print("Employee 4 Salary:",employee_records[3][2])

# 5. Change the salary of the first employee to 33000.
del(employee_records[0][2])
employee_records[0].append(33000)
print("New salary of first employee:",employee_records[0])


# 6. Change the department of the fifth employee to "Python".
print("Employee Dept(old):",employee_records[4])
del(employee_records[4][1]) # ----> Java is deleted so ["Karan", 32000]
del(employee_records[4][1]) # ----> 32000 is deleted so ["Karan"]
employee_records[4].append("Python") #----> Python gets added beside Karan so ["Karan", "Python"]
employee_records[4].append(32000) #-------> 32000 gets added beside Python so ["Karan", "Python", 32000]
print("Employee Dept(new):",employee_records[4]) #----> print the final value,


# 7. Add a new employee record using append(): ["Meera", "Data Analytics", 38000]
employee_records.append(["Meera", "Data Analytics", 38000])
print("New employee record:",employee_records)

# 8. Display the updated nested list.
print("New Employee Record:")
print(employee_records[0])
print(employee_records[1])
print(employee_records[2])
print(employee_records[3])
print(employee_records[4])
print(employee_records[5])

# 9. Access and display the name and salary of the last employee using negative indexing.
print("Name of last employee:",employee_records[-1][-3])
print("Salary of last employee:",employee_records[-1][-1])




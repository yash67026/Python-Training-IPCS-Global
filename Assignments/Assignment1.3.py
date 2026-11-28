# Final Practical Challenge
# Scenario: IT Company Employee Management
# Create your own employee list containing at least five employees. Perform the following operations:
employee_list = [
    ["Aparajit","Java", 38000 ],["Bhoomika", "Python", 28000], 
    ["Chandrika", "Python", 26000], ["Dhanush", "SQL", 32000], 
    ["Piyush", "Java", 26000]
    ]
print("Employee List:",employee_list)

# 1. Display the first and last employees.
print("First Employee Details:",employee_list[0])
print("Last Employee Details:",employee_list[4])

# 2. Display the first three employees using slicing.
print("First 3 Employees:",employee_list[0:3])

# 3. Add two new employees.
employee_list.append(["Anusha", "SQL", 26000])
employee_list.append(["Ashish", "Python", 28000])
print(employee_list)

# 4. Change one employee's name.
employee_list[3][0] = "Harsh"
print("Employee List with updated name:",employee_list)


# 5. Remove one employee.
employee_list.pop(1)
print("After removing one employee:",employee_list)

# 6. Sort the employee names alphabetically.
employee_list.sort()
print("Sorted Alphabetically:",employee_list)

# 7. Create a backup copy of the employee list.
employee_list.copy()
print("Backup Copy:",employee_list)

# 8. Display the total number of employees.
print("Count:",len(employee_list))

# 9. Create a nested list containing employee name, department and salary for at least three employees.
print("Employee Names:","1.",employee_list[0][0],"  ", "2.",employee_list[1][0],"  ","3.",employee_list[2][0])
print("Employee Dept:","1.",employee_list[0][1],"  ", "2.",employee_list[1][1],"  ","3.",employee_list[2][1])
print("Employee Names:","1.",employee_list[0][2],"  ", "2.",employee_list[1][2],"  ","3.",employee_list[2][2])

#or 

print(employee_list[0][0], "     ",employee_list[1][0], "     ", employee_list[2][0])  # Employee name
print(employee_list[0][1],"        ", employee_list[1][1],"         ", employee_list[2][1])  # Department
print(employee_list[0][2],"      ", employee_list[1][2],"         ", employee_list[2][2])  # Salary

# 10. Access and display individual values from the nested list.
print("Names:",employee_list[0][0], "     ",employee_list[1][0], "     ", employee_list[2][0])  # Employee name
print("Dept :", employee_list[0][1],"        ", employee_list[1][1],"         ", employee_list[2][1])  # Department
print("Sal  :", employee_list[0][2],"      ", employee_list[1][2],"        ", employee_list[2][2])  # Salary
# Employee Names
from weakref import ref


employees = ["Aarav", "Diya", "Rohan", "Ananya", "Karan",
             "Meera", "Arjun", "Priya", "Vikram", "Neha"]

# Employee Salaries
salaries = [30000, 35000, 28000, 42000, 32000,
            38000, 45000, 27000, 50000, 33000]

# Employee Departments
departments = ["Python", "Java", "Python", "Data Science",
               "Java", "Data Analytics", "Data Science",
               "Python", "Data Analytics", "Java"]

# Employee Attendance (Days Present)
attendance = [25, 22, 26, 24, 20, 25, 26, 23, 21, 26]

# Daily Tasks Completed
tasks_completed = [45, 38, 50, 48, 30, 46, 55, 35, 42, 48]


# 1. Introduction to Lists and Creating Lists
# Scenario: Employee Information Management
# 1. Create a list named employee_names containing the names of five employees.
employee_names = ["Aarav", "Rohan", "Karan", "Arjun", "Vikram"]
print("Names:",employee_names)

# 2. Create a list named monthly_salaries containing five different employee salaries.
monthly_salaries = [30000, 28000, 32000, 45000, 50000, 33000]
print("Monthly Salary of 5 different employees:",monthly_salaries)

# 3. Create a list named office_departments containing department names such as Python, Java, HR, and Data Analytics.
office_departments = ["Python", "Java", "HR", "Data Analytics", "Data Science"]
print("Departments:",office_departments)

# 4. Create a list named office_equipment containing five items available in an IT office.
office_equipment = ["Adapters", "Computers", "Keyboards", "Mouses", "Printers"]
print("Office Equipments",office_equipment)

# 5. Create an empty list named new_employees to store newly joined employee names.
new_employees = ["Saran", "Harshitha", "Amogh", "Shruthi", "Pranav"]
print("New Employees:",new_employees)

# 2. Accessing List Elements Using Indexing
# Scenario: Employee Record Retrieval
# Use the employees list.
# 6. Display the first employee's name.
first_employee = (employees[0])
print("First Employee:",first_employee)

# 7. Display the third employee's name.
third_employee = (employees[2])
print("Third Employee:",third_employee)

# 8. Display the fifth employee's name.
fifth_employee = (employees[4])
print("Fifth Employee:",fifth_employee)

# 9. Display the last employee using its positive index.
last_employee = (employees[9])
print("Last Employee:",last_employee)

# 10. Display the seventh employee's name.
seventh_employee = (employees[6])
print("Seventh Employee:",seventh_employee)

# 3. Positive and Negative Indexing
# Scenario: Employee Directory
# Use the employees list.
# 11. Display the first employee using positive indexing.
print("First Employee:",employees[0])

# 12. Display the first employee using negative indexing.
print("First Employee:",employees[-10])

# 13. Display the last employee using negative indexing.
print("Last Employee:",employees[-1])

# 14. Display the third employee from the end.
print("Last Employee:",employees[-3])

# 15. Access the fifth employee using both positive and negative indexing.
print("Fifth Employee(positive indexing):",employees[4])
print("Fifth Employee(negative indexing):",employees[-6])


# 4. List Slicing
# Scenario: Department-wise Employee Selection
# Use the employees list.
# 16. Display the first three employees.
print("First 3 Employees:",employees[2:5])

# 17. Display employees from index 2 to index 5.
print("Employees Index from 3 to 5:",employees[3:6])

# 18. Display the last four employees using slicing.
print("Last four employees using slicing:",employees[6:10])

# 19. Display employees from the beginning up to index 6.
print("First 6 Employees:",employees[0:6])

# 20. Display every second employee using slicing.
print(employees[::2])

# 5. Updating and Changing Elements
# Scenario: Employee Record Correction
# Use the employees list.
# 21. The employee name at index 2 was entered incorrectly. Change it to "Rahul".
employees[1] = "Rahul"
print("New Employee List:",employees)

# 22. Change the first employee's name to "Aditya".
employees[0] = "Aditya"
print("New Employee List:",employees)

# 23. Change the last employee's name to "Sneha".
employees[9] = "Sneha"
print("New Employee List:",employees)

# 24. Update the employee at index 4 to "Karthik".
employees[4] = "Karthik"
print("New Employee List:",employees)

# 25. Display the updated employee list.
print("New Employee Final List:",employees)

employees[9] = "Sneha"
print("New Employee List:",employees)

# 6. Adding Elements – append(), insert(), extend()
# Scenario: New Employee Registration
# Use the new_employees empty list.
# 26. Add "Sanjay" using append().
new_employees_empty_list= []
new_employees_empty_list.append("Sanjay")
print("New Employee List(from zero)",new_employees_empty_list)

# 27. Add "Pooja" using append().
new_employees_empty_list.append("Pooja")
print("New Employee List(from zero):",new_employees_empty_list)

# 28. Insert "Rahul" at the beginning using insert().
new_employees_empty_list.insert(0, "Rahul")
print("New Employee List(from zero):",new_employees_empty_list)

# 29. Insert "Kavya" at index 2 using insert().
new_employees_empty_list.insert(2, "Kavya")
print("New Employee List(from zero):",new_employees_empty_list)

# 30. Create another list named interns containing three intern names.
interns = ["Prajwal", "Pavan", "Purushotham"]
print("Interns:",interns)

# 31. Add all interns to new_employees using extend().
new_employees_empty_list.extend(interns)
print("New Employee List(Extended)",new_employees_empty_list)

# 32. Display the final employee registration list.
final_list = new_employees + new_employees_empty_list
print("Final Employee List:",final_list)


# 7. Removing Elements – remove(), pop(), del, clear()
# Scenario: Employee Exit Management
# Create the following list:
resigned_employees = [
     "Aarav", "Diya", "Rohan", "Ananya",
     "Karan", "Meera", "Arjun"
 ]
# 33. Remove "Rohan" using remove().
employees.remove("Rohan")
print("After Rohan is removed:",employees)

# 34. Remove the last employee using pop().
employees.pop(8)
print("Last employee removed using pop:",employees)

# 35. Remove the employee at index 1 using pop().
employees.pop(0)
print("Employee with Index-1 removed:",employees)

# 36. Delete the first employee using del.
del employees[0]
print("After 1st employee is removed:",employees)

# 37. Display the remaining employee list.
print("Remaining employees:",employees)

# 38. Clear all employee records using clear().
employees.clear()
print("Employee records cleared:",employees)


# 8. List Methods – sort(), reverse(), copy()
# Scenario: Salary and Employee Ranking
# Use the salaries list.
# 39. Arrange employee salaries in ascending order using sort().
salaries = [30000, 35000, 28000, 42000, 32000, 38000, 45000, 27000, 50000, 33000]
salaries.sort()
print("Salaries sorted in ascending order:",salaries)

# 40. Arrange employee salaries in descending order.
salaries = [30000, 35000, 28000, 42000, 32000, 38000, 45000, 27000, 50000, 33000]
salaries.sort(key=lambda x: -x)
print("Salaries sorted in descending order:",salaries)

# 41. Reverse the current salary list using reverse().
salaries = [30000, 35000, 28000, 42000, 32000, 38000, 45000, 27000, 50000, 33000]
salaries.sort(reverse = True)
print("Reversed Salary List:",salaries)

# 42. Create a copy of the original employees list using copy().
employees_1 = ["Aarav", "Diya", "Rohan", "Ananya", "Karan","Meera", "Arjun", "Priya", "Vikram", "Neha"]
new_list = employees_1.copy()
print("Copied list:",new_list)

# 43. Change one employee's name in the copied list.
new_list.remove("Neha")
new_list.append("Ramesh")
print("Modified list:",new_list)

# 44. Display both the original and copied lists. Observe whether the original list changes.
print("Original list:",employees_1)
print("Copied list:",new_list)
if (employees != new_list):
    print("Changes Occured:",True)
else:
    print("Changes Occured:",False)



# 9. List Length – len()
# Scenario: Company Workforce Report
# Use the following lists: employees, salaries, departments, attendance, tasks_completed
# 45. Find the total number of employees.
total = len(employees_1)
print("No. of employees:",total)

# 46. Find the total number of salary records.
salary_records = len(salaries)
print("No. of salary records:",salary_records)

# 47. Find the total number of departments recorded in the list.
departments_recorded = len(departments)
print("No. of department records:", departments_recorded)

# 48. Find the total number of attendance records.
attendance_records = len(attendance)
print("No. of attendance records:",attendance_records)

# 49. Compare the lengths of the employee and salary lists.
len1 = len(employees_1)
len2 = len(salaries)
if (len1 == len2):
    print("Employee and salary list lengths are equal:",True)
else:
    print("Employee and salary list lengths are equal:",False)



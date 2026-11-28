# 1. Store five student names in a list.
names = ["Pandu", "Pinky", "Boda", "Kulla", "Kariya"]
print("Student Names:",list(names))

# 2. Store five student marks in another list.
marks = [88, 91, 41, 67, 82]
print("Student Marks:",list(marks))

# 3. Store course details in a tuple.
c_details = ["Digital Communication", "VLSI", "Digital Electronics", "Analog Electronics", "Semiconductors and Microprocessors"]
print("Course Details:",tuple(c_details))
print("Course_1:",c_details[0])
print("Course_2:",c_details[1])
print("Course_3:",c_details[2])
print("Course_4:",c_details[3])
print("Course_5:",c_details[4])

# 4. Store unique student cities in a set.
cities = {"Bengaluru", "Tumkur", "Raichur", "Tiptur", "Hasan", "Bengaluru", "Tiptur"}
print("Unique Cities:",cities)

# 5. Store one student's information in a dictionary.
stdt1 = {"Name": "Pandu", "Marks":"88","Course":"Multiple", "City":"Bengaluru"}
print("One Student's Information:",stdt1)

# 6. Display all student names and marks.
print("Student Names:",names)
print("Student Marks:",marks)

# Calculate the average marks.
avg_marks = sum(marks)/5
print("Average Marks:",avg_marks)

# 8. Display all unique cities.
print("Unique Cities:",cities)

# 9. Add a new student to the list.
names.append("Rajesh")
print("Student Names(New):",names)

# 10. Update the student's information in the dictionary.
print("Updates Student Info:",names)

# LIST (list): A list stores multiple values. It is ordered and mutable (changeable).
# Example 1

marks = [75, 80, 85, 90, 70]

print(marks)
print(marks[0])
print(marks[2])
print(marks[3])
print(marks[4])

#Example 2:
marks = [75, 80, 85, 90, 70]
marks.append(95)
marks.remove(75)

print(marks)
print("Total:", sum(marks))

# 1. Create a list containing five student names.
names = ["Yash", "Khush", "Sanvi", "Rajesh", "Muthu"]
print("Names:",names)

# 2. Add a new student name using `append()`.
names.append("Pallavi")
print("Names:",names)

#3. Remove one student name using `remove()`.
names.remove("Rajesh")
print("Names:",names)

# Sort the marks `[65, 90, 75, 85, 70]` in ascending order.
marks = [65, 90, 75, 85, 70]
print(max(marks))
print(min(marks))

# 5. Find the highest, lowest and total marks using `max()`, `min()` and `sum()`.
print("Highest Marks:",max(marks))
print("Lowest Marks:",min(marks))


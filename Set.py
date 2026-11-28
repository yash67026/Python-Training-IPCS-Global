# SET (set): A set stores unique values. It does not maintain a guaranteed order and does not allow duplicate elements.
#Example 1:
courses = {"Python", "SQL", "Excel", "Python"}
print(courses)
print(len(courses))

#Example 2:
courses = {"Python", "SQL", "Excel"}
courses.add("Power BI")
courses.remove("SQL")
print(courses)

# 1. Create a set containing five programming languages.
p_langs = {"Python", "SQL", "Kotlin", "C++", "C", "SQL"}
print("Five Programing Languages:",p_langs)

# 2. Add `"Java"` to the set.
p_langs.add("Java")
print("Total Programing Languages: ",p_langs)

# 3. Remove one language from the set.
p_langs.remove("Kotlin")
print("New set of Programing Languages: ",p_langs)

#  4. Create a set with duplicate numbers and display the unique values.
p_langs = {"Python", "SQL", "Kotlin", "C++", "C", "SQL", "Java", "Kotlin", "C++"}
print("Unique Languages:",p_langs)


# 5. Check whether `"Python"` exists in the set.
print("Find if Python exists:")
print("Python" in p_langs)

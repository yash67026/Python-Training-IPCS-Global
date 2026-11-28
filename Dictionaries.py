# Dictionaries: 
# Dictionaries are used to store data values in key:value pairs. A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

# Example 1: Creating a simple dictionary
thisdict = {"brand": "Ford",
            "model": "Mustang",
            "year": 1964
}
print(thisdict)

# Dictionary Items: 
# Dictionary items are ordered, changeable, and do not allow duplicates. Dictionary items are presented in key:value pairs, and can be referred to by using the key name.

# Example 2: Print the "brand" value of the dictionary:

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print("Brand:",thisdict["brand"])

# Ordered and Unordered:
# Ordered: When we say that dictionaries are ordered, it means that the items have a defined order, and that order will not change.
# Unordered: Unordered means that the items do not have a defined order, you cannot refer to an item by using an index.

# Changeable: Dictionaries are changeable, meaning that we can change, add or remove items after the dictionary has been created.

# Duplication: Dictionaries cannot have two items with the same key(Duplicates not allowed)
# Example 3:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict)

# We will notice that despite having two values for the key "year" only one value will appear since duplication is not allowed.

# Dictionary Length: To determine how many items a dictionary has, use the len() function:
# Example 4:
print("Length:",len(thisdict))

# Dictionary Items - Data Types
# The values in dictionary items can be of any data type, but from Python's perspective, dictionaries are defined as objects with the data type 'dict'.
# Example 5: 
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(type(thisdict))

# The dict() Constructor: It is also possible to use the dict() constructor to make a dictionary.
# Example 6:
thisdict = dict(name = "John", age = 36, country = "Norway")
print(thisdict)

# Python Collections (Arrays):
# There are four collection data types in the Python programming language:

# List: It is a collection which is ordered and changeable. Allows duplicate members.
# Tuple: It is a collection which is ordered and unchangeable. Allows duplicate members.
# Set: It is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# Dictionary: It is a collection which is ordered** and changeable. No duplicate members.

# Accessing Items:
# 1. You can access the items of a dictionary by referring to its key name, inside square brackets.
# 2. There is also a method called get() that will give you the same result.
# Example: 7
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]
print("Method 1:", x)
#-----------Method 2----------------------
x = thisdict.get("model")
print("Method 2:", x)

# Get Keys Method: 
# The keys() method will return a list of all the keys in the dictionary.
# Example 8:
x = thisdict.keys()
print("Dictionary Keys:",x)

# NOTE: The list of the keys is a view of the dictionary, meaning that any changes done to the dictionary will be reflected in the keys list.
# Example 9: Adding a new item to the original dictionary, and see that the keys list gets updated as well:

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) # before the change

car["color"] = "white"

print("Key Values:",x) # after the change 

# Get Values: The values() method will return a list of all the values in the dictionary.
# Example 10: Make a change in the original dictionary, and see that the values list gets updated as well:
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
x = car.values()
print(x) #before the change
car["year"] = 2020
print(x) #after the change

# Get Items: The items() method will return each item in a dictionary, as tuples in a list.
# Checking if a key exists: To Check if an item exists in the dictionary:
#Example: 11
x = thisdict.items()
print("Items:",x)
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the this dict dictionary")

# Changing Values: Change the year to 2018
thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict["year"] = 2018
print("After changing year value: ",thisdict)

# Adding Items/ Updating Dictionary:
#Adding: Adding an item to the dictionary is done by using a new index key and assigning a value to it.
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict["color"] = "red"
print("Item added:",thisdict)

# Update Dictionary
# The update() method will update the dictionary with the items from a given argument. If the item does not exist, the item will be added.
# NOTE: The argument must be a dictionary, or an iterable object with key:value pairs.
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.update({"color": "red"})
print("Item Updated:",thisdict)

#Removing Item:
# pop: The pop() method removes the item with the specified key name:
# popitem: The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead)
# delete(del): The del keyword removes the item with the specified key name.
# clear: The clear() method empties the dictionary.
#Example 1:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.pop("model")
print("Pop Method:",thisdict)

# Example 2:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.popitem()
print("Pop Item method:",thisdict)

#Example 3:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del thisdict["model"]
print("Delete Method:",thisdict)

#Example 4:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.clear()
print("Clear Method:",thisdict)

###----Looping Through Dictionary----###
#One can create loops through a dictionary by using a for loop.
# When looping through a dictionary, the return value are the keys of the dictionary, but there are methods to return the values as well.
#Example 1:
thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict:
  print("Using loop statements:",x)

#Example 2:
# Print all values in the dictionary, one by one:

thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict:
  print("All values using loop statements:",thisdict[x])

# We can also use the values() method to return values of a dictionary:
# Example 4:
thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict.values():
  print("Using 'values' method:",x)

# You can use the keys() and items() method to return the keys of a dictionary:
# Example 5:
for x in thisdict.keys():
  print("Using Keys Method:",x)
# Loop through both keys and values, by using the items() method:
for x, y in thisdict.items():
  print("Loop through both keys and values:",x, y)

  # Copying a Dictionary:
# You cannot copy a dictionary simply by typing dict2 = dict1, because: dict2 will only be a reference to dict1, and changes made in dict1 will automatically also be made in dict2.
# There are ways to make a copy, one way is to use the built-in Dictionary method copy().
# Example 1: Make a copy of a dictionary with the copy() method:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = thisdict.copy()
print("Copy of Dictionary:",mydict)

# Method 2: Another way to make a copy is to use the built-in function dict().
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = dict(thisdict)
print("Using 'dict' function:",mydict)

# Nested Dictionaries: A dictionary can contain dictionaries, this is called nested dictionaries.
# Example 1:

myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}
print("Nested Dictionary:",myfamily)

# Example 2: Create 3 dictionaries, then create one dictionary that contains all 3 dictionaries.
child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1, 
  "child2" : child2,
  "child3" : child3
}

print("Dictionary, three in one: ",myfamily)

# Accessing Items in Nested Dictionaries: To access items from a nested dictionary, you use the name of the dictionaries, starting with the outer dictionary.
print("Name of Child 2:",myfamily["child2"]["name"])

# Loops through dictionaries:
for x, obj in myfamily.items():
    print(x)

    for y in obj:
        print(y + ':', obj[y])

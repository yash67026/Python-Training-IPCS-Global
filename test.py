import random

list = [12, 29, 34, 10, 16, 22]
print(len(list))

list2 = [[12, 29, 34, 10, 16, 22], [21, 49, 60, 44, 100, 33]] # I want only 100 (print 100)
print(list2[1][4])

# I want 100 in -ve (reverse count)
print(list2[-1][-2])

# 6. Adding elements – append(), insert(), extend(). 
list2 = [[12, 29, 34, 10, 16, 22], [21, 49, 60, 44, 100, 33]]
list2[0].append(10) # add 10 beside 22 ([0][5])
print(list2)

list2[0].insert(4, 10) # I wanted to insert 10 beside 10 itself specifically. 4 = place assigned to value, 10 = value
print(list2)

list2.extend([[34, 67, 82, 56, 77, 91]])
print(list2)

# 7. Removing elements – remove(), pop(), del, clear().
# reomve method 
list2[0].remove(16)
print(list2)

# pop method  specific indexing or the last element if no index is specified
list2[1].pop(4)
print(list2)

# delete method
del list2[0][4]
print(list2)

# 8. List methods – sort(), reverse(), copy().
# Sort:
list3 = [[102, 291, 384, 106, 16, 242], [216, 497, 609, 404, 100, 336]]
list3[0].sort(), list3[1].sort()
print(list3)

# Reverse
list3[0].sort(reverse = True)
print("New list:",list3)

items = ["Telephone", "Washing Machine", "Camera", "Printer", "Speakers", "Air Purifier"]
items.sort()
print("Sorted List:",items)
items.sort(reverse = True)
print("Reversed Sort List:",items)

# Copy
duplicate_copy = items.copy()
print("Copied Data:",duplicate_copy)

# 9. List length – len().
print(len(list3[0]), len(list3[1]))

thislist = ["apple", "banana", "cherry", "dry-fruits", "grapes", "jackfruit", "kiwi", "mango"]
mylist = thislist.copy()
print(mylist)
mylist.reverse()
print(mylist)

# Random 
print(random.sample(mylist, 3)) # ==> prints random samples from given list (mylist, 3)
                                                                 #             ^     ^
                                                                 #       list name   no.of random values to be printed from list
# Slicing:
b = "CLASS ASSIGNMENTS"
print(b[6:9]) # ---> characters from 6 to (9-1) are printed

b1 = "Hello, World!"
print(b1[0:4])

b3 = "Goat Stole Grass and said hello!"
print(len(b3))
print(b3[:2], b3[6:8], b3[26:30], b3[-1:])

# Nested Loop: It is a loop inside another loop. The "inner loop" will be executed one time for each iteration of the "outer loop":
a = ["tasty", "chocolate", "large"]
b = ["cake", "juice", "pizza"]

for x in a:
    for y in b:
        print(x, y)
        pass

# Nested Lists: A nested list is a list that contains another list as its element. It is commonly used to represent matrices or tabular data. Nested elements can be accessed by chaining multiple indexes.
a = [[1, 2], [3, 4]]
print(a[0])
print(a[1][0])

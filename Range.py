# RANGE (range): Range generates a sequence of numbers, commonly used for iteration.
#Example 1:
numbers = range(1, 6)
print(list(numbers))

# Example 2:
numbers = range(2, 11, 2)
print(list(numbers))

# 1. Create a range from 1 to 10 and display it as a list.
num = range(1,11)
print("1. Number Range:",list(num))

# 2. Generate numbers from 5 to 15
num2 = range(5,16)
print("2. Genarate Numbers:", list(num2))

# 3. Generate even numbers from 2 to 20.
num3 = range(2,21)
print("3. Genarate Numbers:", list(num3))


# 4. Generate odd numbers from 1 to 15.
num4 = range(1,16,2)
print("Odd Range:",list(num4))

# 5. Convert a range from 1 to 20 into a list.
num5 = range(1,21)
print("List:",list(num5))

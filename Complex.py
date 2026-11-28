# COMPLEX (complex): A complex number contains a real part and an imaginary part.
# Example 1:

number = 5 + 3j
print(number)
print(type(number))

# Example 2:

number = 10 + 4j
print("Real Part:", number.real)
print("Imaginary Part:", number.imag)

# 1. Create a complex number `5 + 2j`.
comp_num = 5 + 2j
print("1. Complex Number:",comp_num)

# 2. Display its real part.
print("2. Real Part",comp_num.real)

# 3. Display its imaginary part.
print("3. Imaginary Part:",comp_num.imag)

#  4. Create another complex number `3 + 4j`.
comp_num2 = 3 + 4j
print("4. New Complex Number:",comp_num2)

# 5. Add both complex numbers and display the result.
sum = comp_num + comp_num2
print("5. Sum of Complex Numbers:",sum)

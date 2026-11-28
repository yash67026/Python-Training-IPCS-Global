# BYTES (bytes): Bytes stores a sequence of integer values between 0 and 255. It is immutable.
# Example 1:
data = bytes([65, 66, 67])
print(data)
print(type(data))

# Example 2:
data = b"Python"
print(data.decode())

# 1. Create bytes using `[65, 66, 67, 68]`.
data_1 = bytes([65,66,67,68])
print("Byte Values",data_1)

# 2. Display the bytes.
print("Byte Values again:",data_1.decode())

# 3. Check the data type using `type()`.
print("Data Type:",type(data_1))

# 4. Decode the bytes into a string.
print("Decoded Format:",str(data_1))

# 5. Create bytes using `[80, 89, 84, 72, 79, 78]` and decode them.
data_2 = bytes([80, 89, 84, 72, 79, 78])
print("Byte Values of given Data:",data_2)
print(data.decode())


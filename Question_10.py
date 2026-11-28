age = int(input("Enter your age: "))
DL = input("Do you have driving license?")

if age > 18 and DL== "Yes":
    print("You can drive.")
elif age < 18 and DL == "No":
    print("You need a driving license to drive.")
else:
    print("You are too young to drive.")
print("You need a driving license to drive.")
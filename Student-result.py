from token import NAME


name = input("Enter your name: ")

english = int(input("Enter English marks: "))
maths = int(input("Enter Maths marks: "))
computer = int(input("Enter Computer marks: "))
total = english + maths + computer
percentage = (total / 300) * 100

print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

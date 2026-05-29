# print("Hello, World!")
# print("Welcome to Python programming.")
# a=10
# b=20
# print("The sum of a and b is:", a+b)
# print(5==7 and 5>4)
# mark = 10
# # if mark > 9:
# #     print("Excellent")
# if mark > int(input("Enter your mark: ")):
#         print("Excellent")
# mark = int(input("Enter your mark: "))
# if mark >= 15:
#     print("Excellent")
# elif mark >= 10:
#     print("Good")
# else:    
#     print("Needs Improvement")
# fruits = ["apple", "banana", "cherry"]
# print(fruits[0])

Category = {
    "house rent" : 0, 
    "loan Amount" : 0,
    "DPS1" : 0, 
    "DPS2" : 0, 
    "DPS3" : 0, 
    "FDR" : 0
    
}
expenses = []
print("Welcome to Expense Tracker!")

while True:
    print("[1] Add Expense")
    print("[2] View Expenses")
    print("[0] Exit")
    choice =int(input("Enter your choice: "))
    if choice == 1:
        amount = float(input("Enter the amount: "))
        expenses.append(amount)
    elif choice == 2:
        print("Expenses:", expenses)
    else:
        break
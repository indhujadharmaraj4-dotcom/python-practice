employee_name = "Indhuja"
age = 23
experience = 2
performance_score = 95
if age>=18:
    print("Eligible for Job")
elif age<=18:
    print("Not Eligible for Job")
else:
    print("Invalid")
if performance_score>=90:
    print(employee_name,":Excellent")
elif performance_score>=75:
    print(employee_name,":Very Good")
elif performance_score>=50:
    print(employee_name,":Good")
else:
    print("Needs Improvement")

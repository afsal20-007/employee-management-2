from employee import Employee
from developer import Developer
from manager import Manager

employees=[
    Employee(101,"blue","blue@example.com"),
    Developer(301,"Bob","bob@example.com","JavaScript"),
    Manager(401,"Charlie","charlie@example.com",15)
]

for employee in employees:
    print(employee.display_details())
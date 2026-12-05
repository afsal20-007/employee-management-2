from employee import Employee

employee1 = Employee(101,"blue","blue@example.com")
employee2 = Employee(102,"green","green@example.com")
employee3 = Employee(103,"red","red@example.com")


print(employee1.display_details())
print(employee2.display_details())
print(employee3.display_details())

from developer import Developer

developer1 = Developer(201,"Alice","alice@example.com","Python")
print(developer1.display_details())

from manager import Manager

manager1 = Manager(301,"Bob","bob@example.com",10)
print(manager1.display_details())
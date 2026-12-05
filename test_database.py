from employee import Employee
from developer import Developer
from manager import Manager
from database import Database


db=Database()
db.insert_employee(Employee(101,"blue","blue@example.com"))
db.insert_employee(Developer(102,"green","green@example.com","Python"))
db.insert_employee(Manager(103,"yellow","yellow@example.com",5))

for employee in db.get_all_employees():
    print(employee)
class Person:
    def __init__(self, name, staff_id):
        self.name = name
        self.staff_id = staff_id

    def display_info(self):
        print(f"Name: {self.name}, Staff ID: {self.staff_id}")

class Employee(Person):
    def __init__(self, name, staff_id, salary, post):
        self.salary = salary
        self.post = post
        Person.__init__(self, name, staff_id)

object = Employee("Suvan", 61520, 22300, "Bus Captain")
object.display_info()


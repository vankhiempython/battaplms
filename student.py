from book import BaseInfo

class Person:
    def __init__(self, name):
        self.name = name

class Student(Person, BaseInfo): # Inheritance
    def __init__(self, student_id, name, class_name):
        super().__init__(name)
        self.student_id = student_id
        self.class_name = class_name

    def show_info(self): # Polymorphism
        return f"MSV: {self.student_id} | Tên: {self.name} | Lớp: {self.class_name}"
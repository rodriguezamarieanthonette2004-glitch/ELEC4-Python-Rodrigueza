# Name: Marie Anthonette Rodrigueza | Section: IV-BSIT B | Activity: P8 | Date: 2026-12-05

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"I am {self.name}, age {self.age}.")


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print(f"Student: {self.name}, age {self.age}, course {self.course}.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(f"Teacher: {self.name}, age {self.age}, teaches {self.subject}.")


def main():
    people = [
        Person("Morgan Lee", 30),
        Student("Marie Anthonette Rodrigueza", 20, "BSIT"),
        Teacher("Carl Gustaf Patrik B. Ferrer", 35, "Programming")
    ]
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Student and Teacher inherit the common name and age attributes from Person.
# super().__init__() calls the parent constructor so those attributes are set.
# Each child class overrides introduce() to provide a class-specific message.
# The list contains different object types, but the same introduce() call works
# for each object. This is polymorphism: one method call has different behavior.

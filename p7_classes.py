# Name: Marie Anthonette Rodrigueza | Section: IV-BSIT B | Activity: P7 | Date: 2026-12-05

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = None
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            print("Invalid grade. Grade must be 0 to 100.")
            return False
        self.__grade = float(grade)
        return True

    def update_name(self, new_name):
        if new_name.strip():
            self.name = new_name.strip()

    def display(self):
        print(f"{self.student_id} | {self.name} | Grade: {self.get_grade():.2f}")


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"Section {self.section_name} – {self.subject.code}: {self.subject.title}")
        for student in self.students:
            student.display()


def main():
    python_subject = Subject("ELEC4", "Python Programming")
    section = Section("IV-BSIT B", python_subject)
    s1 = Student("001", "Marie Anthonette Rodrigueza", 88)
    s2 = Student("002", "Jamie Cruz", 91)
    s3 = Student("003", "Taylor Reyes", 79)
    for student in [s1, s2, s3]:
        section.add_student(student)
    print("Updating student 001 grade to 92.")
    s1.set_grade(92)
    print("Trying invalid grade 150:")
    s2.set_grade(150)
    section.list_students()


if __name__ == "__main__":
    main()

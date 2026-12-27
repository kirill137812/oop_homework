class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self.average_grade():.1f}")

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress):
            student.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer)
                and course in lecturer.courses_attached
                and course in self.courses_in_progress):
            lecturer.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'

    def average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        courses_in_progress = ', '.join(self.courses_in_progress) or 'нет'
        finished_courses = ', '.join(self.finished_courses) or 'нет'
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self.average_grade():.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()


def avg_student_grades_by_course(students, course):
    all_grades = [
        grade
        for student in students
        if course in student.grades
        for grade in student.grades[course]
    ]
    if not all_grades:
        return 0.0
    return sum(all_grades) / len(all_grades)


def avg_lecturer_grades_by_course(lecturers, course):
    all_grades = [
        grade
        for lecturer in lecturers
        if course in lecturer.grades
        for grade in lecturer.grades[course]
    ]
    if not all_grades:
        return 0.0
    return sum(all_grades) / len(all_grades)


if __name__ == "__main__":
    lecturer_1 = Lecturer('Иван', 'Иванов')
    lecturer_2 = Lecturer('Пётр', 'Петров')
    reviewer_1 = Reviewer('Some', 'Buddy')
    reviewer_2 = Reviewer('Пётр', 'Петров')
    student_1 = Student('Ruoy', 'Eman', 'М')
    student_2 = Student('Алёхина', 'Ольга', 'Ж')

    lecturer_1.courses_attached += ['Python', 'C++']
    lecturer_2.courses_attached += ['Python', 'Java']
    reviewer_1.courses_attached += ['Python', 'C++']
    reviewer_2.courses_attached += ['Python', 'Java']

    student_1.courses_in_progress += ['Python', 'Git']
    student_1.finished_courses += ['Введение в программирование']
    student_2.courses_in_progress += ['Python', 'Java']
    student_2.finished_courses += ['Git']

    reviewer_1.rate_hw(student_1, 'Python', 9)
    reviewer_1.rate_hw(student_1, 'Python', 10)
    reviewer_1.rate_hw(student_2, 'Python', 8)
    reviewer_2.rate_hw(student_2, 'Java', 7)

    student_1.rate_lecture(lecturer_1, 'Python', 9)
    student_1.rate_lecture(lecturer_1, 'Python', 10)
    student_2.rate_lecture(lecturer_1, 'Python', 8)
    student_2.rate_lecture(lecturer_2, 'Java', 7)
    student_2.rate_lecture(lecturer_2, 'Python', 6)

    print(isinstance(lecturer_1, Mentor))
    print(isinstance(reviewer_1, Mentor))
    print(lecturer_1.courses_attached)
    print(reviewer_1.courses_attached)

    print(lecturer_1)
    print(reviewer_1)
    print(student_1)

    print("Сравнение лекторов:")
    print(lecturer_1 > lecturer_2)
    print(lecturer_1 < lecturer_2)
    print(lecturer_1 == lecturer_2)
    print(lecturer_1 != lecturer_2)

    print("Сравнение студентов:")
    print(student_1 > student_2)
    print(student_1 < student_2)
    print(student_1 == student_2)
    print(student_1 != student_2)

    print(avg_student_grades_by_course([student_1, student_2], 'Python'))
    print(avg_lecturer_grades_by_course([lecturer_1, lecturer_2], 'Python'))
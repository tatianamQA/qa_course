from sqlalchemy import ForeignKey, String, Table, Column, URL, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
import random


class Base(DeclarativeBase):
    pass


students_courses = Table(
    "students_courses",
    Base.metadata,
    Column("student_id", ForeignKey("students.id"), primary_key=True),
    Column("course_id", ForeignKey("courses.id"), primary_key=True),
)

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    courses: Mapped[list["Course"]] = relationship(
        secondary=students_courses, back_populates="students"
    )


class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(20))
    students: Mapped[list["Student"]] = relationship(
        secondary=students_courses, back_populates="courses"
    )


Base_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="1234",
    host="localhost",
    port=5432,
    database="students_base",
)

engine = create_engine(Base_url, echo=False)
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


with Session(engine) as session:
    courses = [
        Course(title="Python"),
        Course(title="C#"),
        Course(title="JavaScript"),
        Course(title="Java"),
        Course(title="C++"),
    ]

    students = []
    for i in range(1, 21):
        student = Student(name=f"Student {i}")

        count = random.randint(2, 3)
        student.courses = random.sample(courses, count)
        students.append(student)

    session.add_all(courses)
    session.add_all(students)
    session.commit()


def student_add(name, course_title):
    with Session(engine) as session:
        course = session.scalar(
            select(Course).where(Course.title == course_title)
        )
        if course is None:
            print(f"Курс '{course_title}' не знайдено")
            return
        student = Student(name=name)
        student.courses.append(course)
        session.add(student)
        session.commit()


def get_students_by_course(course_title):
    with Session(engine) as session:
        course = session.scalar(
            select(Course).where(Course.title == course_title)
        )
        if course is None:
            print(f"Курс '{course_title}' не знайдено")
            return
        print(f"Студенти курсу {course_title}: ")
        for student in course.students:
            print(student.name)



def get_courses_by_student(name):
    with Session(engine) as session:
        student = session.scalar(
            select(Student).where(Student.name == name)
        )
        if student is None:
            print(f"Студента '{name}' не знайдено")
            return
        print(f"Курси студента {name}:")
        for course in student.courses:
            print(course.title)


def update_student_name(old_name, new_name):
    with Session(engine) as session:
        student = session.scalar(
            select(Student).where(Student.name == old_name)
        )
        if student is None:
            print(f"Студента '{old_name}' не знайдено")
            return
        student.name = new_name
        session.commit()
    print(f"Студента '{old_name}' перейменовано на '{new_name}'")


def delete_student(name):
    with Session(engine) as session:
        student = session.scalar(
            select(Student).where(Student.name == name)
        )
        if student is None:
            print(f"Студента '{name}' не знайдено")
            return
        session.delete(student)
        session.commit()
    print(f"Студента '{name}' видалено")


student_add("Olga", "Python")
# student_add("Test", "Pyton")
#Курс 'Pyton' не знайдено

get_courses_by_student("Olga")
get_students_by_course("Python")


update_student_name("Student 1", "Ivan")
delete_student("Student 2")
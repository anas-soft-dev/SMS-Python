from config import filename
import helper as hp
import json

def add():
    students = hp.read_json_file()
    student = hp.get_student_data()
    students.append(student)
    hp.write_json_file(students)
    

def view():
    students = hp.read_json_file()
    for student in students:
        print("name : ", student['name'])
        print("Roll Number : ", student['roll_no'])
        print("Age : ", student['age'])
        print("email : ", student['email'])
        print("Gender : ", student['gender'])
        print("created at : ", student['created_at'])
        print("="*44)

def remove():
    rollno = input("enter roll no to remove : ")

    students = hp.read_json_file()

    is_found = False
    for student in students:
        if student["roll_no"] == rollno:
            students.remove(student)
            is_found=True
            break
    
    if is_found:
        hp.write_json_file(students)
    else:
        print("student not found with this roll no")

def update():
    rollno = input("enter roll no to remove : ")
    students = hp.read_json_file()
    is_found = False
    for index,student in enumerate(students):
        if student["roll_no"] == rollno:
            students[index] = hp.get_student_data()
            is_found=True
            break

    if is_found:
        hp.write_json_file(students)
    else:
        print("student not found with this roll no")
    


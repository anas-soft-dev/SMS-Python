import datetime
import json
from config import filename

def menu():
    print("="*10+"STUDENT MANAGMENT SYSTEM"+"="*10)
    print("press -> 1 : Add student")
    print("press -> 2 : Edit student")
    print("press -> 3 : Remove student")
    print("press -> 4 : View student")
    print("press -> 5 : Search student")
    print("press -> 0 : Exit")
    print("="*44)
    return input("Choice : ")

def get_student_data():
    roll = input("Enter Roll No. : ").strip()
    while is_roll_exist(roll):
        roll = input("Alread Exist Enter Roll No. Again: ").strip()
    name = input("Enter Name : ").strip()
    email = input("Enter Email : ").strip()
    age = input("Enter Age : ").strip()
    gender = input("Enter Gender (F/M) :").strip().upper()
    student = {
        "name": name,
        "email": email,
        "roll_no": roll,
        "age": age,
        "gender": gender,
        "created_at":datetime.datetime.now().strftime("%m-%d-%Y")
    }
    return student


def read_json_file():
    try:
        with open(filename,"r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except Exception:
        students = []
    return students

def write_json_file(students):
    try:
        with open(filename,"w") as file:
            input()
            json.dump(students,file,indent=4)
    except Exception as e:
        print("Error",e)
    else:
        print("Success")

def is_roll_exist(rollno):
    students = read_json_file()
    for student in students:
        if student.get("roll_no") == rollno:
            return True
    return False

#Khaile Vallejo
#Module 8.2 Assignment

import json

def display_students(student_list):
   #Display student info

    for student in student_list:
        print(
            f"{student['L_Name']}, "
            f"{student['F_Name']} : "
            f"ID = {student['Student_ID']} , "
            f"Email = {student['Email']}"
        )


# load json file
with open("Student.json", "r") as file:
    students = json.load(file)

print("\nORIGINAL STUDENT LIST\n")

display_students(students)

# add new student
students.append(
    {
        "F_Name": "Khaile",
        "L_Name": "Vallejo",
        "Student_ID": 12345,
        "Email": "kvallejo@gmail.com"
    }
)

print("\nUPDATED STUDENT LIST\n")

display_students(students)

# write updated list back to json file
with open("Student.json", "w") as file:
    json.dump(students, file, indent=4)

print("\nThe student.json file has been updated.")
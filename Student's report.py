# Students score manager
students = {}


def add_student():
    name = input("Enter the name of student: ")
    subject = input("Enter the subject name: ")
    score = float(input("Enter the subject score: "))
    student = {
        "name": name,
        "subject": subject,
        "score": score,
    }
    print("Student's record added successfully. \n")

    students.update(student)

def view_student():
    if not students:
        print("No student data recorded. \n")
        return
    for name, info in students.items():
        remark = remarks(info['score'])
        print(f"Name: {name}, Subject: {info['subject']}, Score: {info['score']}, Remark: {remark}")


def calculate_average():
    if not students:
        print("No student's data to calculate. \n")
        return
    average = sum(info["score"] for info in students.values()) / len(students)
    print(f"Class Average: {average:.2f}\n")


def highest_score():
    if not students:
        print("No students recorded. \n")
        return
    highest = max(students, key=lambda name: students[name]["score"])
    score = students[highest]["score"]
    remark = remarks(score)
    print(f"Top Student: {highest} with score {score} - {remark}\n")


def remarks(score):
    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Very Good"
    elif score >= 60:
        return "Good"
    elif score >= 50:
        return "Pass"
    else:
        return " Fail! Needs Improvement"

while True:
    print("Student Database Score System")
    print("1.Add students")
    print("2. View students")
    print("3. Class average")
    print("4. Highest score")
    print("5.Exit")



    choice = input("Choose an option: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_student()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        highest_score()
    elif choice == "5":
        exit()
    else:
        print("Invalid choice. \n")
    

    











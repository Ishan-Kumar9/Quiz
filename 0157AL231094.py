'''
Name: Ishan Kumar
Enrollment: 0157AL231094
Batch: 5
Batch Time: 10:30 - 12:10
'''

import os
import json
import random
import datetime

QUESTIONS_FOLDER = "questions"
STUDENTS_FILE = "students.json"
SCORES_FILE = "scores.json"

students = {}
scores = []
current_user = ""
logged = False
is_admin = False


def load_data():
    global students, scores

    if os.path.exists(STUDENTS_FILE):
        with open(STUDENTS_FILE, "r") as f:
            try:
                students = json.load(f)
            except:
                students = {}
    else:
        students = {}

    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, "r") as f:
            try:
                scores = json.load(f)
            except:
                scores = []
    else:
        scores = []


def save_data():
    with open(STUDENTS_FILE, "w") as f:
        json.dump(students, f, indent=4)

    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f, indent=4)


def register():
    global students

    username = input("Enter username: ")
    if username in students:
        print("Username already exists.")
        return

    password = input("Enter password: ")
    name = input("Enter full name: ")
    roll_no = input("Enter roll number: ")
    branch = input("Enter branch: ")
    year = input("Enter year: ")
    email = input("Enter email: ")
    phone = input("Enter phone: ")
    address = input("Enter address: ")
    dob = input("Enter date of birth: ")
    gender = input("Enter gender: ")

    students[username] = {
        "password": password,
        "name": name,
        "roll": roll_no,
        "branch": branch,
        "year": year,
        "email": email,
        "phone": phone,
        "address": address,
        "dob": dob,
        "gender": gender
    }

    save_data()
    print("\nRegistration successful!\n")


def login():
    global logged, current_user, is_admin

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "admin123":
        logged = True
        is_admin = True
        print("\nWelcome Admin!\n")
        admin_menu()
        return

    if username in students and students[username]["password"] == password:
        logged = True
        current_user = username
        print(f"\nWelcome {students[username]['name']}!\n")
        student_menu()
    else:
        print("Invalid username or password.")


def show_profile():
    user = students[current_user]
    print("\n------ PROFILE ------")
    for k, v in user.items():
        if k != "password":
            print(f"{k.capitalize()}: {v}")


def load_questions(category):
    file_path = os.path.join(QUESTIONS_FOLDER, f"{category.lower()}.txt")

    if not os.path.exists(file_path):
        print("Category file not found.")
        return []

    with open(file_path, "r") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    questions = []
    for i in range(0, len(lines), 6):
        try:
            questions.append({
                "question": lines[i],
                "options": lines[i+1:i+5],
                "answer": lines[i+5].strip().upper()
            })
        except:
            pass

    return questions


def attempt_quiz():
    category = input("Enter category (DSA/DBMS/PYTHON): ").lower()
    qlist = load_questions(category)

    if not qlist:
        print("No questions available.")
        return

    random.shuffle(qlist)
    selected = qlist[:5]

    score = 0
    for i, q in enumerate(selected, 1):
        print(f"\nQ{i}. {q['question']}")
        for opt in q["options"]:
            print(opt)

        ans = input("Enter answer (A/B/C/D): ").upper()
        if ans == q["answer"]:
            score += 1
        else:
            print("Incorrect!")

    print(f"\nYour Score: {score}/{len(selected)}")

    scores.append({
        "roll": students[current_user]["roll"],
        "category": category.upper(),
        "score": score,
        "out_of": len(selected),
        "datetime": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    save_data()


def view_score():
    roll = students[current_user]["roll"]
    user_scores = [s for s in scores if s["roll"] == roll]

    if not user_scores:
        print("\nNo scores yet.\n")
        return

    print("\n------ YOUR SCOREBOARD ------\n")
    for s in user_scores:
        print(f"{s['category']}: {s['score']}/{s['out_of']}  ({s['datetime']})")


def admin_menu():
    while True:
        print('''
------ ADMIN MENU ------
1. View Students
2. View All Scores
3. Logout
''')
        ch = input("Enter choice: ")

        if ch == "1":
            print("\nRegistered Students:")
            for u, d in students.items():
                print(f"- {u} ({d['roll']}) - {d['name']}")
        elif ch == "2":
            print("\n------ ALL SCORES ------")
            for s in scores:
                print(f"{s['roll']}: {s['category']} {s['score']}/{s['out_of']} on {s['datetime']}")
        elif ch == "3":
            logout()
            break
        else:
            print("Invalid choice")


def student_menu():
    while True:
        print('''
------ STUDENT MENU ------
1. Show Profile
2. Attempt Quiz
3. View Scoreboard
4. Logout
''')

        ch = input("Enter choice: ")

        if ch == "1":
            show_profile()
        elif ch == "2":
            attempt_quiz()
        elif ch == "3":
            view_score()
        elif ch == "4":
            logout()
            break
        else:
            print("Invalid choice")


def logout():
    global current_user, logged, is_admin
    current_user = ""
    logged = False
    is_admin = False
    print("\nLogged out successfully.\n")


def main():
    load_data()

    while True:
        print('''
=========== QUIZ SYSTEM ===========
1. Register
2. Login
3. Exit
''')
        ch = input("Enter choice: ")

        if ch == "1":
            register()
        elif ch == "2":
            login()
        elif ch == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()

import csv,os,sys

# Creating folders for data storage

os.makedirs('database', exist_ok=True)
os.makedirs(os.path.join('database', 'Teacher'), exist_ok=True)
os.makedirs(os.path.join('database', 'Student'), exist_ok=True)
os.makedirs(os.path.join('database', 'Student', 'classes'), exist_ok=True)

for i in range(1, 13):
    class_folder = os.path.join('database', 'Student', 'classes', str(i))
    os.makedirs(class_folder, exist_ok=True)
    for subfolder in ['A', 'B', 'C', 'D']:
        os.makedirs(os.path.join(class_folder, subfolder), exist_ok=True)

f0 = open(r'database\Teacher\registeacher.csv','a',newline='')
f0.close()
divisions = ['A','B','C','D']

# CS project

mails = ['@gmail.com','@yahoo.com','@outlook.com','@hotmail.com']

def regis():
    f = open(r'database\Teacher\registeacher.csv', 'a', newline='')
    f.close()
    print("Welcome to TEACHERS  REGISTRATION PAGE of MITHIBHAI COLLEGE")
    while True:
       Name = input("Enter your name: ")
       if Name.replace(' ','').isalpha() == False:
           print('--------------------\nInappropriate Name\n--------------------')
       else:
           break

    while True:
        try:
            age = input("Enter your age: ")
            if age.isnumeric() == False:
                print('--------------------\nInappropriate age\n--------------------')
                continue
            elif int(age) > 60 or int(age) < 21:
                print('--------------------\nInappropriate age\n--------------------')
            else:
                break
        except ValueError:
            print('--------------------\nInappropriate age\n--------------------')

    print()
    print('--------------------\nOnly Gmail,Yahoo,Outlook and Hotmail are accepted\n--------------------')
    while True:
         email = input("Enter your email: ")
         if email.lower()[-10:] in mails:
            break
         elif email.lower()[-12:] in mails:
            break
         else:
            print('Inappropriate Email')
    f1 = open(r'database\Teacher\registeacher.csv', 'r', newline='')
    w = csv.reader(f1)
    c = 0
    for ch in w:
        if ch[4] == email.lower():
            c = 1
    f1.close()
    if c == 0:
        password = input('Set your password: ')
        f = open(r'database\Teacher\registeacher.csv', 'r')
        r = csv.reader(f)
        n = 1
        for ch in r:
            if ch[0]:
                n = int(ch[0]) + 1
        f.close()
        f1 = open(r'database\Teacher\registeacher.csv', 'a', newline='')
        l = [n, Name, password, age, email]
        w = csv.writer(f1)
        w.writerow(l)
        f1.close()
        print('Your unique id is:', n)
        print('--------------------\nRegistration Success\n--------------------')
        print()
    else:
        print('--------------------\nEmail Already Exists\n--------------------')
        print()


def after_login_students(x, y, i, p):
    base = '\\'
    stupath = 'database\\Student\\classes' + base + x + base + y + base + 'studentdetails' + y.lower() + '.csv'
    mrkpath = 'database\\Student\\classes' + base + x + base + y + base + 'marks' + y.lower() + '.csv'
    path = 'database\\Student\\classes' + base + x + base + y + base + 'Assignments' + y.lower() + '.txt'

    while True:
        print("--------------------")
        print("1. Display Marks\n2. Assignments\n3. Logout")
        print("--------------------")
        c = int(input("Enter choice: "))

        if c == 1:
            if not os.path.exists(mrkpath):
                print("--------------------")
                print("Marks not entered yet")
                print("--------------------")
                continue

            found = False
            with open(stupath, 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[-2] == i and row[-1] == p:
                        roll_no = row[0]
                        name = row[1]
                        found = True
                        break

            if not found:
                print("--------------------")
                print("Student not found")
                print("--------------------")
                continue

            with open(mrkpath, 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[0] == roll_no:
                        print("--------------------")
                        print(f"Roll number: {roll_no}\nName: {name}")
                        print(f"Marks: Physics: {row[1]}, Chemistry: {row[2]}, Math: {row[3]}, English: {row[4]}, Computer Science: {row[5]}")
                        print("--------------------")
                        break
                else:
                    print("--------------------")
                    print(f"Marks not entered for roll number: {roll_no}")
                    print("--------------------")

        elif c == 2:
            while True:
                print("--------------------")
                print("1. Display Assignments\n2. Submit Assignment\n3. Go Back")
                print("--------------------")
                c2 = int(input("Enter choice: "))

                if c2 == 1:
                    if not os.path.exists(path) or os.stat(path).st_size == 0:
                        print("--------------------")
                        print("No assignments available at the moment.")
                        print("--------------------")
                    else:
                        with open(path, 'r') as f:
                            print("--------------------")
                            print(f.read())
                            print("--------------------")

                elif c2 == 2:
                    sub_path = 'database\\Student\\classes' + base + x + base + y + base + 'submitted_assignments'
                    os.makedirs(sub_path, exist_ok=True)

                    found = False
                    with open(stupath, 'r') as f:
                        reader = csv.reader(f)
                        for row in reader:
                            if row[-2] == i and row[-1] == p:
                                roll_no = row[0]
                                found = True
                                break

                    if not found:
                        print("--------------------")
                        print("Student not found")
                        print("--------------------")
                        continue

                    sub_file = os.path.join(sub_path, roll_no + "submitted.txt")
                    num = input("Enter assignment number: ")

                    if not os.path.exists(path) or os.stat(path).st_size == 0:
                        print("--------------------")
                        print("No assignments available to submit.")
                        print("--------------------")
                        continue

                    with open(path, 'r') as f:
                        assignments = f.readlines()

                    for assignment in assignments:
                        if assignment.startswith(num + " "):
                            print("--------------------")
                            print(f"Assignment: {assignment.strip()}")
                            ans = input("Enter your answer: ")
                            with open(sub_file, 'a') as f:
                                f.write(f"{num} {ans}\n")
                            print("Assignment submitted")
                            print("--------------------")
                            break
                    else:
                        print("--------------------")
                        print("Assignment not found")
                        print("--------------------")

                elif c2 == 3:
                    break

        elif c == 3:
            print("--------------------")
            print("Logging out...")
            print("--------------------")
            start()
            break


def login(c):
    print()
    if c == 1:
        while True:
            print('Enter 1 to login using id\nEnter 2 to login using email: ')
            x = input('Enter 3 to Go Back: ')
            if x == '1' or x == '2':
                while True:
                    if x == '1':
                        y = 0
                        choice = input('Enter id: ')
                    else:
                        choice = input("Enter email id: ")
                        y = 4
                    f = open(r'database\Teacher\registeacher.csv', 'r')
                    r = csv.reader(f)
                    n = 0
                    for ch in r:
                        if ch[y] == choice:
                            n = 1
                            c = ch
                    if n == 1:
                        p = input('Enter password: ')
                        if c[2] == p:
                            after_login()
                            break
                        else:
                            print('--------------------\nIncorrect Password\n--------------------')
                    else:
                        print('--------------------\nIncorrect email or id\n--------------------')
                    f.close()
                break
            elif x == '3':
                start()
            else:
                print('--------------------\nEnter A Valid Option\n--------------------')
    elif c == 3:
        while True:
            x = input('Enter Class: ')
            if x.isnumeric():
                if int(x) > 0 and int(x) < 13:
                    while True:
                        y = input('Enter Division: ').upper()
                        if y.isalpha() and y in divisions:
                            break
                        else:
                            print('--------------------\nEnter A Valid Division\n--------------------')
                    break
                else:
                    print('--------------------\nEnter Class from range 1 to 12\n--------------------')
            else:
                print('Enter A Valid Class')
        base = '\\'
        path = 'database\Student\classes' + base + x + base + y + base + 'studentdetails' + y.lower() + '.csv'
        f = open(path, 'a', newline='')
        f.close()
        f1 = open(path,'r')
        r1 = csv.reader(f1)
        if list(r1):
            while True:
                uid = input('Enter Student Unique ID: ')
                password = input('Enter password: ')
                success = 0
                f2 = open(path,'r')
                r2 = csv.reader(f2)
                for ch in r2:
                    if ch[-2] == uid:
                        if ch[-1] == password:
                            success = 1
                            break
                    else:
                        success = -1
                f2.close()
                f1.close()
                if success == 1:
                    after_login_students(x,y,uid,password)
                    break
                elif success == 0 or success == -1:
                    print('--------------------\nUID or Password is wrong\n--------------------')
        else:
            f1.close()
            print('--------------------\nNo details of student\n--------------------')
            start()

def after_login():
    print('--------------------\nLOGIN SUCCESS\n--------------------')
    a = input('Enter 1 for student details\nEnter 2 for assignment details\nEnter 3 for marks entry\nEnter 4 to log out: ')
    if a == '4':
        start()
    elif a in ['1','2','3']:
        while True:
            x = input('Enter Class: ')
            if x.isnumeric():
                if int(x) > 0 and int(x) < 13:
                    while True:
                        y = input('Enter Division: ').upper()
                        if y.isalpha() and y in divisions:
                            break
                        else:
                            print('--------------------\nEnter A Valid Division\n--------------------')
                    break
                else:
                    print('--------------------\nEnter Class from range 1 to 12\n--------------------')
            else:
                print('--------------------\nEnter A Valid Class\n--------------------')
        while True:
            if a == '1':
                while True:
                    print('Enter 1 to edit student details\nEnter 2 to display student details: ')
                    b = input('Enter 3 to Go Back: ')
                    if b == '2':
                        display_student_details(x, y)
                        break
                    elif b == '1':
                        while True:
                            c = input('Enter 1 to Add students\nEnter 2 to delete entries\nEnter 3 to edit entries\nEnter 4 to go back: ')
                            if c in ['1', '2', '3']:
                                break
                            if c == '4':
                                after_login()
                                break
                            else:
                                print('--------------------\nEnter A Valid Option\n--------------------')
                        edit_student(c, x, y)
                        break
                    elif b == '3':
                        after_login()
                        break
                    else:
                        print('--------------------\nEnter A Valid Option\n--------------------')
            elif a == '2':
                assignment_details(x, y)
                break
            elif a == '3':
                marks_entry(x, y)
                break
    else:
        print('--------------------\nInvalid option\n--------------------')
        after_login()


def edit_student(c,x,y):
    base = '\\'
    path = 'database\Student\classes' + base + x + base + y + base + 'studentdetails' + y.lower() + '.csv'
    f = open(path,'a',newline='')
    f.close()
    if c == '1':
        f = open(path,'a',newline='')
        while True:
             roll = input('Enter Roll number: ')
             if roll.isnumeric():
                 break
             else:
                 print('--------------------\nEnter A Valid Roll Number\n--------------------')
        Name = input('Enter Name:  ')
        while True:
             age = input('Enter Age: ')
             if age.isnumeric():
                 break
             else:
                 print('--------------------\nEnter A Valid Age\n--------------------')
        uid = input('Enter Unique Student ID: ')
        pasword = input('Enter password: ')/.
        l = [roll,Name,age,uid,pasword]
        w = csv.writer(f)
        w.writerow(l)
        f.close()

    elif c == '2':
        f = open(path,'r')
        r = csv.reader(f)
        l = []
        for ch in r:
            l.append(ch)
        f.close()
        while True:
              roll = input('Enter roll number of the student to delete details: ')
              if roll.isnumeric():
                  break
              else:
                  print('--------------------\nEnter A Valid Roll Number\n--------------------')
        l2 = []
        n = 0
        for ch in l:
            if ch[0] == roll:
                n = 1
                pass
            else:
                l2.append(ch)
        if n == 1:
            f1 = open(path,'w', newline='')
            w = csv.writer(f1)
            w.writerows(l2)
            f1.close()
            print('Details of Roll Number',roll,'Deleted')
        else:
            print('--------------------\nRoll Number Not Found\n--------------------')

    elif c == '3':
        while True:
              roll = input('Enter Roll Number of Student to Edit Details: ')
              if roll.isnumeric():
                  break
              else:
                  print('--------------------\nEnter A Valid Roll Number\n--------------------')
        f = open(path, 'r')
        r = csv.reader(f)
        l = []
        n = c = 0
        for ch in r:
            if ch:
                c = 1
                if ch[0] == roll:
                    n = 1
                l.append(ch)
        f.close()
        if c == 1 and n == 1:
            x = int(input("Enter 1 to edit name\n Enter 2 to edit age:  "))
            if x == 1:
                newname = input('Enter New Name: ')
                for ch in l:
                    if ch[0] == roll:
                        l[l.index(ch)][1] = newname
            elif x == 2:
                newage = int(input('Enter New Age'))
                for ch in l:
                    if ch[0] == roll:
                        l[l.index(ch)][2] = newage
            f2 = open(path, 'w', newline='')
            w = csv.writer(f2)
            w.writerows(l)
            f2.close()
        elif c==0:
            print('--------------------\nFile is not present for class',x,'division',y,'\n--------------------')
        elif n==0:
            print('--------------------\nRoll no. not found\n--------------------')


def display_student_details(x,y):
    while True:
        base = '\\'
        path = 'database\Student\classes' + base + x + base + y + base + 'studentdetails' + y.lower() + '.csv'
        f = open(path, 'a', newline='')
        f.close()
        print('Enter 1 to display details using roll number\nEnter 2 to display details of all students: ')
        a = input('Enter 3 to Go Back: ')
        if a == '1':
            while True:
                b = input('Enter roll number: ')
                if b.isnumeric():
                    break
                else:
                    print('Enter A Valid Roll Number')
            f1 = open(path, 'r')
            r = csv.reader(f1)
            n = c = heading = 0
            for ch in r:
                if ch:
                    n = 1
                    if ch[0] == b:
                        if heading == 0:
                            print('Roll No.--Name--Age')
                            heading = 1
                        print(ch)
                        c = 0
                    else:
                        c = 1
            if n == 0:
                print('File is empty')
                c = 0
            if c == 1:
                print('Roll number not found')
            f1.close()
        elif a == '2':
            f2 = open(path, 'r')
            r = csv.reader(f2)
            n = heading = 0
            for ch in r:
                if ch:
                    if heading == 0:
                        print('Roll No.--Name--Age')
                        heading = 1
                    n = 1
                    print(ch)
            if n == 0:
                print('File is empty')
            f2.close()
        elif a == '3':
            after_login()
        else:
            print('Enter A Valid Option')

def assignment_details(x,y):
       base = '\\'
       path = 'database\Student\classes' + base + x + base + y + base + 'Assignments' + y.lower() + '.txt'
       f = open(path, 'a')
       f.close()
       while True:
           c = input('Enter 1 to add assignments\nEnter 2 to display assignments\nEnter 3 to delete assignment\nEnter 4 to go back: ')
           if c == '1':
               f = open(path, 'r')
               alldata = f.readlines()
               data = input('Enter Assignment: ')
               if len(alldata) > 0:
                   last = str(int(alldata[-1][0]) + 1)
                   writedata = last + ' ' + data + '\n'
               else:
                   last = '1'
                   writedata = last + ' ' + data + '\n'
               f.close()
               f1 = open(path, 'a')
               f1.write(writedata)
               f1.close()
               print(f'Assignment number {last} Added Successfully')
           elif c == '2':
               f = open(path, 'r')
               a = f.read()
               if len(a) > 0:
                   print('--------------------------\nALL ASSIGNMENTS:')
                   print(a,end='--------------------------')
                   print()
               else:
                   print('--------------------\nNo Assignments given\n--------------------')
               f.close()
           elif c == '3':
               f = open(path, 'r')
               a = f.readlines()
               f.close()
               if len(a)>0:
                   d = input('Enter Assignment Number to delete: ')
                   i = -1
                   for ch in a:
                       if ch[0] == d:
                           i = a.index(ch)
                   if i == -1:
                       print('--------------------\nAssignment not found\n--------------------')
                   else:
                       del a[i]
                       f = open(path,'w')
                       f.writelines(a)
                       f.close()
                       print('--------------------\nAssignment Deleted\n--------------------')
               else:
                   print('--------------------\nNo Assignments in File\n--------------------')
           elif c == '4':
               after_login()
               break


def marks_entry(x, y):
    base = '\\'
    stupath = 'database\\Student\\classes' + base + x + base + y + base + 'studentdetails' + y.lower() + '.csv'
    mrkpath = 'database\\Student\\classes' + base + x + base + y + base + 'marks' + y.lower() + '.csv'

    while True:
        print("\nMain Menu:")
        print("1. Add marks of students")
        print("2. Display marks of students")
        print("3. Edit marks")
        print("4. Exit")
        choice = input("Enter your choice (1/2/3/4): ")

        if choice == '1':
            while True:
                try:
                    stu_file = open(stupath, 'r')
                    students = list(csv.reader(stu_file))
                    stu_file.close()

                    if not students:
                        print("Student details file is empty.")
                        break

                    try:
                        marks_file = open(mrkpath, 'r')
                        existing_marks = {row[0]: row[1:] for row in csv.reader(marks_file)}
                        marks_file.close()
                    except FileNotFoundError:
                        existing_marks = {}

                    new_marks = []
                    for student in students:
                        roll_number = student[0]
                        name = student[1]

                        if roll_number in existing_marks:
                            continue

                        print(f"\nEnter marks for {name} (Roll No: {roll_number}):")
                        physics = input("Physics: ")
                        chemistry = input("Chemistry: ")
                        math = input("Math: ")
                        english = input("English: ")
                        cs = input("Computer Science: ")

                        new_marks.append([roll_number, physics, chemistry, math, english, cs])

                    if new_marks:
                        marks_file = open(mrkpath, 'a', newline='')
                        writer = csv.writer(marks_file)
                        writer.writerows(new_marks)
                        marks_file.close()
                        print("\nMarks added successfully.")
                    else:
                        print("\nAll data has been added. For further changes, edit marks.")
                    break
                except FileNotFoundError:
                    print("Student details file not found.")
                    break

                back = input("\nPress 'B' to go back to the main menu: ").lower()
                if back == 'b':
                    break

        elif choice == '2':
            while True:
                try:
                    stu_file = open(stupath, 'r')
                    students = list(csv.reader(stu_file))
                    stu_file.close()

                    if not students:
                        print("Student details file is empty.")
                        break

                    try:
                        marks_file = open(mrkpath, 'r')
                        marks = {row[0]: row[1:] for row in csv.reader(marks_file)}
                        marks_file.close()

                        print("\n1. Display marks by roll number")
                        print("2. Display marks of all students")
                        print("3. Go back to main menu")
                        sub_choice = input("Enter your choice (1/2/3): ")

                        if sub_choice == '1':
                            roll_number = input("Enter Roll Number: ")
                            if roll_number in marks:
                                print(f"Marks for Roll No {roll_number}: {marks[roll_number]}")
                            else:
                                print("No marks found for the entered roll number.")
                        elif sub_choice == '2':
                            for student in students:
                                roll_number = student[0]
                                name = student[1]
                                if roll_number in marks:
                                    print(f"{name} (Roll No: {roll_number}): {marks[roll_number]}")
                                else:
                                    print(f"{name} (Roll No: {roll_number}): No marks found.")
                        elif sub_choice == '3':
                            break
                        else:
                            print("Invalid choice.")
                    except FileNotFoundError:
                        print("Marks file is empty.")
                        break
                except FileNotFoundError:
                    print("Student details file not found.")
                    break

        elif choice == '3':
            while True:
                try:
                    stu_file = open(stupath, 'r')
                    students = list(csv.reader(stu_file))
                    stu_file.close()

                    if not students:
                        print("Student details file is empty.")
                        break

                    try:
                        marks_file = open(mrkpath, 'r')
                        marks = {row[0]: row[1:] for row in csv.reader(marks_file)}
                        marks_file.close()

                        roll_number = input("\nEnter Roll Number to edit marks (or press 'B' to go back): ").lower()
                        if roll_number == 'b':
                            break

                        if roll_number in marks:
                            print("Current marks:", marks[roll_number])
                            physics = input("Physics: ")
                            chemistry = input("Chemistry: ")
                            math = input("Math: ")
                            english = input("English: ")
                            cs = input("Computer Science: ")

                            marks[roll_number] = [physics, chemistry, math, english, cs]

                            marks_file = open(mrkpath, 'w', newline='')
                            writer = csv.writer(marks_file)
                            writer.writerows([[roll, *mark] for roll, mark in marks.items()])
                            marks_file.close()
                            print("\nMarks updated successfully.")
                        else:
                            print("No marks found for the entered roll number.")
                    except FileNotFoundError:
                        print("Marks file is empty.")
                        break
                except FileNotFoundError:
                    print("Student details file not found.")
                    break

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


def marks_entry(x, y):
    base = '\\'
    stupath = 'database\\Student\\classes' + base + x + base + y + base + 'studentdetails' + y.lower() + '.csv'
    mrkpath = 'database\\Student\\classes' + base + x + base + y + base + 'marks' + y.lower() + '.csv'

    while True:
        c = input("1. Add marks\n2. Display Marks\n3. Edit Marks\n4. Go back\nEnter your choice (1/2/3/4): ")

        if c == '1':
            while True:
                try:
                    stu_file = open(stupath, 'r')
                    students = list(csv.reader(stu_file))
                    stu_file.close()
                    if not students:
                        print("Student details file is empty.")
                        break
                    try:
                        marks_file = open(mrkpath, 'r')
                        existing_marks = {row[0]: row[1:] for row in csv.reader(marks_file)}
                        marks_file.close()
                    except FileNotFoundError:
                        existing_marks = {}
                    new_marks = []
                    for student in students:
                        roll_number = student[0]
                        name = student[1]
                        if roll_number in existing_marks:
                            continue
                        print(f"\nEnter marks for {name} (Roll No: {roll_number}):")
                        physics = input("Physics: ")
                        chemistry = input("Chemistry: ")
                        math = input("Math: ")
                        english = input("English: ")
                        cs = input("Computer Science: ")
                        new_marks.append([roll_number, physics, chemistry, math, english, cs])
                    if new_marks:
                        marks_file = open(mrkpath, 'a', newline='')
                        writer = csv.writer(marks_file)
                        writer.writerows(new_marks)
                        marks_file.close()
                        print("\nMarks added successfully.")
                    else:
                        print("\nAll data has been added. For further changes, edit marks.")
                    break
                except FileNotFoundError:
                    print("Student details file not found.")
                    break
                back = input("\nPress 'B' to go back to the main menu: ").lower()
                if back == 'b':
                    break
        elif c == '2':
            while True:
                try:
                    stu_file = open(stupath, 'r')
                    students = list(csv.reader(stu_file))
                    stu_file.close()
                    if not students:
                        print("Student details file is empty.")
                        break
                    try:
                        marks_file = open(mrkpath, 'r')
                        marks = {row[0]: row[1:] for row in csv.reader(marks_file)}
                        marks_file.close()
                        print("\n1. Display marks by roll number")
                        print("2. Display marks of all students")
                        print("3. Go back to main menu")
                        c1 = input("Enter your choice (1/2/3): ")
                        if c1 == '1':
                            roll_number = input("Enter Roll Number: ")
                            if roll_number in marks:
                                print(f"Marks for Roll No {roll_number}: {marks[roll_number]}")
                            else:
                                print("No marks found for the entered roll number.")
                        elif c1 == '2':
                            print('Marks: Physics - Chemistry - Math - English - Computer Science')
                            for student in students:
                                roll_number = student[0]
                                name = student[1]
                                if roll_number in marks:
                                    print(f"{name} (Roll No: {roll_number}): {marks[roll_number]}")
                                else:
                                    print(f"{name} (Roll No: {roll_number}): No marks found.")
                        elif c1 == '3':
                            break
                        else:
                            print("Invalid choice.")
                    except FileNotFoundError:
                        print("Marks file is empty.")
                        break
                except FileNotFoundError:
                    print("No Student Details.")
                    break
        elif c == '3':
            while True:
                try:
                    f3 = open(stupath, 'r')
                    r_data = list(csv.reader(f3))
                    f3.close()
                    if not r_data:
                        print("Student details file is empty.")
                        break
                    try:
                        marks_file = open(mrkpath, 'r')
                        marks = {row[0]: row[1:] for row in csv.reader(marks_file)}
                        marks_file.close()
                        roll_number = input("\nEnter Roll Number to edit marks (or press 'B' to go back): ").lower()
                        if roll_number == 'b':
                            break
                        if roll_number in marks:
                            print("Current marks:", marks[roll_number])
                            physics = input("Physics: ")
                            chemistry = input("Chemistry: ")
                            math = input("Math: ")
                            english = input("English: ")
                            cs = input("Computer Science: ")
                            marks[roll_number] = [physics, chemistry, math, english, cs]
                            marks_file = open(mrkpath, 'w', newline='')
                            writer = csv.writer(marks_file)
                            writer.writerows([[roll, *mark] for roll, mark in marks.items()])
                            marks_file.close()
                            print("\nMarks updated successfully.")
                        else:
                            print("No marks found for the entered roll number.")
                    except FileNotFoundError:
                        print("Marks file is empty.")
                        break
                except FileNotFoundError:
                    print("Student details file not found.")
                    break
        elif c == '4':
            after_login()
            break
        else:
            print("Invalid choice. Please try again.")


def start():
    while True:
        choice = input("\nPress 1 for Teacher login\nPress 2 for registration(teachers only)\nPress 3 for student login: ")
        if choice == '1':
            login(1)
        elif choice == '2':
            regis()
            print()
            while True:
                print('To register another account press 1')
                ch = input('To login press 2: ')
                if ch == '1':
                    regis()
                elif ch == '2':
                    login(1)
                    break
                else:
                    print('Enter A Valid Option')
        elif choice == '3':
            login(3)
        else:
            print()
            print('Enter A Valid Option')
            print()

while True:
     print("Welcome to Mithibai College of Excellence")
     global sch
     sch = input("Press 1 to know more about this exciting college_ To exit press 2: ")
     if sch == '1':
         # college logo will be added using graphics
         gift_emoji = '\U0001F381'
         print(gift_emoji, "  Unlock Your Future at Mithibhai college ")
         print(
             "Are you ready to embark on a journey of knowledge, discovery, and personal growth? Look no further than Mithibai college, where excellence meets opportunity!")
         question_mark_emoji = '\u2753'
         print("Why Choose Mithibhai ", question_mark_emoji)
         bullet_point = '\u2022'
         print(bullet_point,
               "Academic Excellence: Our distinguished faculty members are experts in their fields, committed to providing top-notch education and fostering critical thinking skills.")
         print(bullet_point,
               "Cutting-Edge Facilities: Explore state-of-the-art laboratories, libraries, and collaborative spaces designed to enhance your learning experience.")
         print(bullet_point,
               "Global Perspective: Join a diverse and inclusive community of students from around the world. Immerse yourself in a multicultural environment that prepares you for success in a globalized world.")
         print(bullet_point,
               "Career Development: Our career services team is dedicated to helping you achieve your professional goals. From internships to networking events, we provide the support you need to excel in your chosen field.")
         print(bullet_point,
               "Innovation and Research: Mithibai is at the forefront of groundbreaking research and innovation. Join a community that values creativity and encourages you to push the boundaries of knowledge.")

         print("---------------------------------------------------------------")
         print("---------------------------------------------------------------")
         break
     elif sch == '2':
         sys.exit()
     else:
         print('Invalid option')


print(" Welcome to mithibhai college of excellence")
print("REGISTRATION DETAILS")
start()
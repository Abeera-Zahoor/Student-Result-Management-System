
class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):

        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")

        physics = int(input("Enter Physics marks out of 100: "))
        maths = int(input("Enter Maths marks out of 100: "))
        computer = int(input("Enter Computer marks out of 100: "))

        new_students = {
            "ID": student_id,
            "name": name,
            "subject": {"physics": physics,
                        "maths": maths,
                        "computer": computer}}

        self.students.append(new_students)
        print("student added sucssefully!")

    def view_student(self):
        if not self.students:
            print("\nNo student records available.")
            return

        print("\n========== STUDENT RECORDS ==========")

        for s in self.students:
            print(f"Student ID: {s['ID']}, Student Name: {s['name']}")
            print(
                f"Subject Physics: {s['subject']['physics']} | Subject Maths: {s['subject']['maths']} | Subject Computer: {s['subject']['computer']}")

    def search_student(self):
        search_id = input("Enter student ID to search").strip()

        if not search_id.isdigit():
            print("Invalid ID")
            return

        for s in self.students:
            if s['ID'] == search_id:
                print("\nID Found!")
                print(
                    f"ID: {s['ID']}, Name: {s['name']}")
                return
        print("\nID not Found!")

    def calculate_result(self):
        total = 0
        per = 0

        search_id = input("Enter student ID to search").strip()

        if not search_id.isdigit():
            print("Invalid ID")
            return

        for s in self.students:
            if s['ID'] == search_id:
                print("\nID Found!")

                physics = s['subject']['physics']
                maths = s['subject']['maths']
                computer = s['subject']['computer']

                total = physics + maths + computer
                per = (total/300) * 100

                print("\n========== STUDENT RESULT ==========")
                print(f"Student Name : {s['name']}")
                print("-----------------------------------")
                print(f"Physics      : {physics}/100")
                print(f"Maths        : {maths}/100")
                print(f"Computer     : {computer}/100")
                print("-----------------------------------")
                print(f"Total Marks  : {total}/300")
                print(f"Percentage   : {per:.2f}%")

                s["total"] = total
                s["percentage"] = per

                if per >= 90:
                    print("Grade: A+")
                elif per >= 80:
                    print("Grade: A")
                elif per >= 70:
                    print("Grade: B")
                elif per >= 60:
                    print("Grade: C")
                elif per >= 50:
                    print("Grade: D")
                else:
                    print("Grade: F")
                return

        print("\nID not Found!")

    def show_topper(self):

        if not self.students:
            print("No student records available.")
            return

        for s in self.students:
            if "percentage" not in s:
                print("Please calculate all student results first.")
                return

        topper = self.students[0]

        for s in self.students:
            if s["percentage"] > topper["percentage"]:
                topper = s

        print("\n========== TOPPER ==========")
        print("ID:", topper["ID"])
        print("Name:", topper["name"])
        print("Percentage:", topper["percentage"], "%")
        print("Total Marks:", topper["total"])

    def sort_students(self):

        if not self.students:
            print("No student records available.")
            return

        for s in self.students:
            if "percentage" not in s:
                print("Please calculate all results first.")
                return

        def get_percentage(student):
            return student["percentage"]

        sorted_students = sorted(
            self.students,
            key=get_percentage,
            reverse=True
        )

        print("\n===== STUDENTS SORTED BY PERCENTAGE =====")

        for s in sorted_students:
            print(f"ID         : {s['ID']}")
            print(f"Name       : {s['name']}")
            print(f"Percentage : {s['percentage']:.2f}%")

    def menu(self):
        while True:
            print("\n===================================")
            print("      STUDENT RESULT SYSTEM")
            print("===================================")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Calculate Result")
            print("5. Show Topper")
            print("6. Sort Students by Percentage")
            print("7. Exit")
            print("-----------------------------------")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_student()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.calculate_result()
            elif choice == "5":
                self.show_topper()
            elif choice == "6":
                self.sort_students()
            elif choice == "7":
                print("\nThank you for using Student Result System!")
                break
            else:
                print("\nInvalid choice. Please try again.")


student_system = StudentManagement()
student_system.menu()

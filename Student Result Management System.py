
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
        if len(self.students) != 0:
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

                print(f"Physics: {physics}/100")
                print(f"Maths: {maths}/100")
                print(f"Computer: {computer}/100")

                print(f" Total marks of {s['name']} is: {total} ")
                print(f"Percentage: {per}%")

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
            print(s["ID"], s["name"], s["percentage"], "%")

    def menu(self):
        while True:
            print("1. add student")
            print("2. view all students")
            print("3. search student")
            print("4. calculate result")
            print("5. show topper student")
            print("6. sort student by marks")
            print("7. exit")

            choice = input("Enter your choice!")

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
                break
            else:
                print("Invalid choice. Please try again.")


student_system = StudentManagement()
student_system.menu()

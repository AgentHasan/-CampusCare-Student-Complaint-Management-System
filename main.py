
# ============================================================
# PROJECT NAME: CAMPUSCARE
# STUDENT COMPLAINT MANAGEMENT SYSTEM
# LANGUAGE: PYTHON
# ============================================================

# MODULE 1: INITIAL DATA AND CONFIGURATION

complaints = []

categories = (
    "Academic",
    "Infrastructure",
    "Hostel",
    "Administration",
    "Other"
)

hod_password = "HOD@123"


# MODULE 2: STUDENT INFORMATION

def collect_student_details():

    print("\n--- STUDENT INFORMATION ---")

    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")
    branch = input("Enter branch: ")
    year = input("Enter academic year: ")

    return name, roll_number, branch, year


# MODULE 3: COMPLAINT SUBMISSION

def submit_complaint(next_id):

    print("\n--- COMPLAINT REGISTRATION ---")

    name, roll, branch, year = collect_student_details()

    print("\nSelect complaint category:")

    for i in range(len(categories)):
        print(i + 1, ".", categories[i])

    choice = input("Enter category number: ")

    while not choice.isdigit() or int(choice) < 1 or int(choice) > len(categories):
        print("Invalid category. Please try again.")
        choice = input("Enter category number: ")

    category = categories[int(choice) - 1]

    description = input("\nDescribe your complaint: ")

    complaint = {
        "id": next_id,
        "name": name,
        "roll": roll,
        "branch": branch,
        "year": year,
        "category": category,
        "description": description,
        "status": "Pending",
        "response": "No response yet"
    }

    complaints.append(complaint)

    print("\n================================")
    print("COMPLAINT REGISTERED SUCCESSFULLY")
    print("Your Complaint ID is:", next_id)
    print("Please save this ID for future tracking.")
    print("================================")

    return next_id + 1


# MODULE 4: COMPLAINT SEARCH AND STATUS TRACKING

def find_complaint(complaint_id):

    for complaint in complaints:

        if complaint["id"] == complaint_id:
            return complaint

    return None


def track_complaint():

    print("\n--- TRACK YOUR COMPLAINT ---")

    complaint_id = input("Enter complaint ID: ")
    roll = input("Enter your roll number: ")

    if not complaint_id.isdigit():
        print("Invalid complaint ID.")
        return

    complaint = find_complaint(int(complaint_id))

    if complaint is not None and complaint["roll"] == roll:

        print("\n--- COMPLAINT DETAILS ---")
        print("Complaint ID:", complaint["id"])
        print("Category:", complaint["category"])
        print("Description:", complaint["description"])
        print("Current Status:", complaint["status"])
        print("HOD Response:", complaint["response"])

    else:
        print("\nComplaint not found. Check your details.")


# MODULE 5: HOD AUTHENTICATION

def hod_login():

    print("\n--- HOD LOGIN ---")

    for attempt in range(3):

        password = input("Enter HOD password: ")

        if password == hod_password:
            print("\nLogin successful!")
            return True

        else:
            print("Incorrect password.")
            print("Attempts remaining:", 2 - attempt)

    print("\nAccess denied. Maximum attempts reached.")
    return False


# MODULE 6: DISPLAY COMPLAINTS

def display_complaint(complaint):

    print("\n-------------------------------")
    print("Complaint ID:", complaint["id"])
    print("Student Name:", complaint["name"])
    print("Roll Number:", complaint["roll"])
    print("Branch:", complaint["branch"])
    print("Academic Year:", complaint["year"])
    print("Category:", complaint["category"])
    print("Description:", complaint["description"])
    print("Status:", complaint["status"])
    print("HOD Response:", complaint["response"])
    print("-------------------------------")


def view_all_complaints():

    print("\n--- ALL REGISTERED COMPLAINTS ---")

    if len(complaints) == 0:
        print("No complaints registered yet.")

    else:
        for complaint in complaints:
            display_complaint(complaint)


# MODULE 7: CATEGORY-WISE COMPLAINT MANAGEMENT

def view_by_category():

    print("\n--- CATEGORY-WISE COMPLAINTS ---")

    for i in range(len(categories)):
        print(i + 1, ".", categories[i])

    choice = input("Select category number: ")

    while not choice.isdigit() or int(choice) < 1 or int(choice) > len(categories):
        print("Invalid choice.")
        choice = input("Select category number: ")

    selected_category = categories[int(choice) - 1]

    found = False

    for complaint in complaints:

        if complaint["category"] == selected_category:
            display_complaint(complaint)
            found = True

    if found == False:
        print("No complaints found in this category.")


# MODULE 8: HOD RESPONSE AND STATUS UPDATE

def update_complaint():

    print("\n--- UPDATE COMPLAINT ---")

    complaint_id = input("Enter complaint ID: ")

    if not complaint_id.isdigit():
        print("Invalid complaint ID.")
        return

    complaint = find_complaint(int(complaint_id))

    if complaint is None:
        print("Complaint not found.")
        return

    display_complaint(complaint)

    print("\nSelect new status:")
    print("1. Pending")
    print("2. In Progress")
    print("3. Resolved")

    choice = input("Enter your choice: ")

    while choice not in ("1", "2", "3"):
        print("Invalid choice.")
        choice = input("Enter your choice: ")

    if choice == "1":
        complaint["status"] = "Pending"

    elif choice == "2":
        complaint["status"] = "In Progress"

    else:
        complaint["status"] = "Resolved"

    response = input("Enter HOD response: ")

    complaint["response"] = response

    print("\nComplaint updated successfully!")


# MODULE 9: HOD PORTAL

def hod_portal():

    if hod_login() == False:
        return

    while True:

        print("\n========== HOD DASHBOARD ==========")
        print("1. View all complaints")
        print("2. View complaints by category")
        print("3. Update complaint and respond")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_all_complaints()

        elif choice == "2":
            view_by_category()

        elif choice == "3":
            update_complaint()

        elif choice == "4":
            print("HOD logged out successfully.")
            break

        else:
            print("Invalid choice. Try again.")


# MODULE 10: STUDENT PORTAL

def student_portal(next_id):

    while True:

        print("\n========== STUDENT PORTAL ==========")
        print("1. Register a complaint")
        print("2. Track complaint")
        print("3. Back to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            next_id = submit_complaint(next_id)

        elif choice == "2":
            track_complaint()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Try again.")

    return next_id


# MAIN PROGRAM: INTEGRATION OF ALL MODULES

def main():

    next_id = 1001

    print("\n========================================")
    print("          WELCOME TO CAMPUSCARE")
    print("   STUDENT COMPLAINT MANAGEMENT SYSTEM")
    print("========================================")

    while True:

        print("\n============= MAIN MENU =============")
        print("1. Student Portal")
        print("2. HOD Portal")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            next_id = student_portal(next_id)

        elif choice == "2":
            hod_portal()

        elif choice == "3":
            print("\nThank you for using CampusCare!")
            print("Exiting application...")
            break

        else:
            print("Invalid choice. Please try again.")


# PROGRAM EXECUTION

main()
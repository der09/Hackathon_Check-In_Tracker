# Diane Hsieh 
# AM 

workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()

def main_menu(): 

    print() 
    print("========== HACKATHON CHECK-IN ==========")
    print() 
    print("1. View Workshops")
    print("2. Look Up a Registration ")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    print() 
    menu_choice = (input("Enter your choice: ").strip())
    return menu_choice
menu_choice = main_menu()


def valid_menu_choice(menu_choice): 
    valid_choice = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    while menu_choice not in valid_choice: 
        print("Invalid choice")
        menu_choice = main_menu()
    return menu_choice

choice = valid_menu_choice(menu_choice)

def view_workshops(workshops): 
    for i, workshop in enumerate(workshops): 
        print(f"{i + 1}.workshop")

def look_up_a_registration(registrations): 
    print() 
    in_registration = False 
    question_name = ((input("Enter name: ").lower()).strip())

    if question_name == "": 
        print("Empty. Invalid ")
        question_name = ((input("Enter name: ").lower()).strip())

    for name in registrations(): 
        if name == question_name: 
            print(f"Workshop: {registrations[name]}")
            in_registration = True 

    if in_registration == False: 
        print("Invalid name")

def check_in_a_student(registrations): 
    print() 
    in_registration = False 
    question_name = ((input("Enter name: ").lower()).strip())

    if question_name == "": 
        print("Empty. Invalid ")
        question_name = ((input("Enter name: ").lower()).strip())
    
    for name in registrations(): 
        if name == question_name: 
            if name in checked_in: 
                print("This student is already checked in.")
            else: 
                checked_in.add(question_name)
                print("Student is now checked in.")
            in_registration = True 
    
    if in_registration == False: 
        print("Student not found ")

def view_attendance_report(registrations, checked_in): 
    registrations_set = set(registrations_set)
    length_registrations = len(registrations)
    length_checked_in = len(checked_in)
    set_difference = registrations_set.difference(checked_in)
    missing_students = len(set_difference)
    sorted_set_difference = sorted(set_difference)

    print() 
    print("========== ATTENDANCE REPORT ==========")
    print("Registered students:", length_registrations)
    print("Checked In:", length_checked_in)
    print("Still waiting for:", missing_students)
    print() 
    if missing_students == 0: 
        print("Everyone is checked in!")
    else: 
        print(sorted_set_difference)

def remove_one_check_in(checked_in): 
    if len(checked_in) == 0: 
        print("There are no check-ins to remove.")
    else: 
        removed = checked_in.pop()
        print(removed, "was removed from the checked in.")

def clear_all_check_ins(checked_in):
    volunteer_answer = ((input("Are you sure you want to clear attendance?: ").strip()).lower())
    answer = ["yes", "no"]
    while volunteer_answer not in answer: 
        print("Error")
        volunteer_answer = ((input("Are you sure you want to clear attendance?: ").strip()).lower())
    if volunteer_answer == "yes": 
        cleared_checked_in = checked_in.clear()
    else: 
        print("Reset canceled.")

def register_new_student(registrations):
    name = ((input("What is your name?: ").strip()).lower())
    if name in registrations: 
        print("This student is already registered.")
        menu_choice = main_menu 
        choice = valid_menu_choice(menu_choice)
    else: 
        added_workshop = int(input("Enter workshop number: "))
        options = ["1", "2", "3"]
        if added_workshop not in options: 
            print("Error")
            added_workshop = int(input("Enter workshop number: "))
            registrations[name] = workshops[int(added_workshop) - 1]
            print(f"{name} is registered for {workshops[int(added_workshop) - 1]}.")

def change_a_student_workshop(workshops, registrations): 
    print()
    name = ((input("What is your name: ").strip()).lower())
    while name == "": 
        print("Name can't be empty")
        print() 
        name = ((input("What is your name: ").strip()).lower())





while user_choice != "10": 
    if user_choice == "2": 
        view_workshops(workshops)
    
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
        print(f"{i + 1}.{workshop}")

def look_up_a_registration(registrations): 
    print() 
    in_registration = False 
    question_name = ((input("Enter name: ").lower()).strip())

    if question_name == "": 
        print("Empty. Invalid ")
        question_name = ((input("Enter name: ").lower()).strip())

    for name in registrations: 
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
    
    for name in registrations: 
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
    registrations_set = set(registrations)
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

    print()
    print()
    print()
    print("=============== ATTENDANCE BY WORKSHOP ===============")
    print()
    register = {} 
    check_in = {} 

    for w in workshops: 
        count = 0 
        count1 = 0 
        register[w] = 0 
        check_in[w] = 0 

        for i, s in registrations.items(): 
            if s == w: 
                count += 1 
                register[w] = count 

        for i in checked_in: 
            if registrations[i] == w:
                count1 += 1 
                check_in[w] = count1

    list_register = list(register)
    for i in list_register: 
        print(f"{i} - {register[i]} registered, {check_in[i]} checked in. ")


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

def workshoppo(workshops):
    view = view_workshops(workshops)
    added_workshop = (input("Enter workshop number: ").strip())
    options = ["1", "2", "3"]
    if added_workshop not in options: 
        print()
        print("Error")
        added_workshop = (input("Enter workshop number: ").strip())

    return added_workshop


def register_new_student(registrations):
    print()
    name = ((input("What is your name?: ").strip()).lower())
    while name == "": 
        print()
        print("Name cannot be empty")
        print()
        name = ((input("What is your name?: ").strip()).lower())
        print()

    list_registration = list(registrations)
    if name in list_registration: 
        print("This student is already registered.")
        menu_choice = main_menu 
        choice = valid_menu_choice(menu_choice)
    else: 
        print() 
        view_workshops(workshops) 
        print() 
        new = workshoppo(workshops)
        registrations[name] = workshops[int(new) - 1]
        print(f"{name} is registered for {workshops[int(new) - 1]}.")

def change_a_student_workshop(workshops, registrations): 
    print()
    list_registration = list(registrations)
    name = ((input("What is your name: ").strip()).lower())
    while name == "": 
        print("Name can't be empty")
        print() 
        name = ((input("What is your name: ").strip()).lower())

    if name not in list_registration:
        print()
        print("Student not found")
        print()
    else: 
        print(f"Student's current workshop: {registrations[name]}")
        print() 
        new = workshoppo(workshops)
        print() 
        registrations[name] = workshops[int(new) - 1]
        print(f"{name} is registered for {workshops[int(new) - 1]}.")


def view_check_ins_for_workshop(workshops, checked_in, registrations):
    print()
    new = workshoppo(workshops)
    workshopp = set() 
    for i, workshop in registrations.items():
        if workshop == workshops[int(new) - 1]:
            workshopp.add(i)

    checked = checked_in.intersection(workshop)
    if len(checked) == 0: 
        print(f"No students have checked in for {workshops[int(new)]}")
    else: 
        print(f"=============== {workshops[int(new) - 1]} Check-Ins ===============")
        print()
        print(f"Checked in: {len(workshop)}")

        sorted = sorted(workshop) 
        for i in sorted: 
            print(f"- {i}")






while choice != "10": 
    if choice == "1": 
        view_workshops(workshops)
    elif choice == "2": 
        look_up_a_registration(registrations)
    elif choice == "3": 
        check_in_a_student(registrations)
    elif choice == "4": 
        view_attendance_report(registrations, checked_in)
    elif choice == "5": 
        remove_one_check_in(checked_in)
    elif choice == "6": 
        clear_all_check_ins(checked_in)
    elif choice == "7": 
        register_new_student(registrations)
    elif choice == "8": 
        change_a_student_workshop(workshops, registrations)
    elif choice == "9": 
        view_check_ins_for_workshop(workshops, checked_in, registrations)

    menu_choice = main_menu()
    choice = valid_menu_choice(menu_choice)

print() 
print()
print("Goodbye and thank you")
print()
print()
print()


"""
Why is a tuple a good choice for the workshop names? When would a list be a better choice?
    It's a good choice because it can't be changed after it's created. A list would be better if I needed to add remove or change the workshop names. 

What changes in the dictionary when you register a new student? What changes when you move an existing student to a different workshop?
    The dictionary gets a new student name and their assigned workshop. When the student is moved their workshop in the dictionary gets changed. 

Which menu option uses set difference, and which uses set intersection? Explain what each operation finds.
    Option 4 is the set difference and uses it to find who registered but didn't check in. Option 9 find who was checked in and registered which is set intersection. 

What does .pop() return? Why do you check whether the set is empty before calling it?
    It returns and removes a random item from a set. You check if the set is empty because that way you can prevent an error. 

After using .clear(), what happens to the check-ins and the registrations?
    The check-ins and registrations are all removed and they become empty. 
"""
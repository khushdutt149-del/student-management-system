import random
import time

student = {}
# Storing user credentials
user_credentials = {
    "password": "admin123",
    "phone": "987654321"  # Registered mobile number
}

def add_student(student_id, name, marks):
    student[student_id] = {"name": name, "marks": marks}
    print(name, "ADDED SUCCESSFULLY")

def view_all_student():
    if len(student) == 0:
        print("NO STUDENT FOUND")
        return
    for student_id, details in student.items():
        print(student_id, "-", details["name"], "- Marks :", details["marks"])

def search_students(student_id):
    if student_id in student:
        details = student[student_id]
        print("FOUND", details["name"], " - Marks :", details["marks"])
    else:
        print("No student found with id:", student_id)

def show_menu():
    print("""
 ---------------------------------------------
 |      Student Management System (SMS)      |
 |              1. Add Students              |
 |              2. View all students         |
 |              3. Search Students           |
 |              4. Exit                      |
 ---------------------------------------------
""")

def handle_forgot_password():
    print("\n--- PASSWORD RESET ---")
    entered_phone = input("Enter your registered mobile number: ")
    
    if entered_phone == user_credentials["phone"]:
        # Generate a random 4-digit OTP code
        otp_code = str(random.randint(1000, 9999))
        print(f"\n[SMS SENT] Code sent to +91-XXXXXX{user_credentials['phone'][-4:]}: {otp_code}")
        
        entered_otp = input("Enter the 4-digit code received on your phone: ")
        if entered_otp == otp_code:
            new_password = input("Enter your new password: ")
            user_credentials["password"] = new_password
            print("Password reset successful! Please log in with your new password.\n")
            return True
        else:
            print("Invalid verification code! Password reset failed.\n")
            return False
    else:
        print("Mobile number not found in our records.\n")
        return False

def authenticate_user():
    max_attempts = 3
    attempts = 0

    print("--- LOGIN REQUIRED ---")
    while attempts < max_attempts:
        print("\nOptions: Enter password OR type 'FORGOT' if you forgot your password.")
        user_input = input("Enter password: ").strip()

        if user_input.upper() == "FORGOT":
            if handle_forgot_password():
                attempts = 0  # Reset attempt limit on successful password reset
                continue
            else:
                attempts += 1
                continue

        if user_input == user_credentials["password"]:
            print("\nAccess Granted! Welcome to the system.\n")
            return True
        else:
            attempts += 1
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"Incorrect password. Remaining attempts: {remaining}")
            else:
                print("\nMaximum attempts reached. Access denied!")
                return False

def run_program():
    if not authenticate_user():
        return

    start_time = time.time()

    while True:
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            student_id = input("Enter Student ID: ")
            name = input("Enter Student name: ")
            marks = int(input("Enter Student marks: "))
            add_student(student_id, name, marks)
        elif choice == "2" :
            view_all_student()
        elif choice == "3":
            student_id = input("Enter Student ID: ")
            search_students(student_id)
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Enter a valid choice from 1 to 4")

    end_time = time.time()
    total_seconds = int(end_time - start_time)
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    
    print(f"\nSession ended. You were active for {minutes} minute(s) and {seconds} second(s).")
    print("HAVE A GREAT DAY. GOODBYE!")

# Run the program
run_program()
# Section 1: Basic Conditional Checks

# Exercise 1.1: Check if a number is positive or negative
number_val = float(input("Please enter a number: "))
if number_val >= 0:
    print("Result: The number is positive or zero.")
else:
    print("Result: The number is negative.")

# Exercise 1.2: Check voting eligibility
user_age = int(input("Please enter your age: "))
if user_age >= 18:
    print("Status: You are eligible to vote.")
else:
    print("Status: You are not eligible to vote yet.")

# Exercise 1.3: Check even or odd parity
integer_input = int(input("Please enter an integer: "))
if integer_input % 2 == 0:
    print(f"-> {integer_input} is an even number.")
else:
    print(f"-> {integer_input} is an odd number.")


# Section 2: Nested Conditionals & Financial Logic

# Exercise 2.1: College admission eligibility check
score = float(input("Enter your exam score: "))
applicant_age = int(input("Enter applicant age: "))

if score >= 60:
    if 17 <= applicant_age <= 25:
        print("Admission Decision: Approved.")
    else:
        print("Admission Decision: Denied (Applicant age out of valid range).")
else:
    print("Admission Decision: Denied (Minimum exam score not reached).")

# Exercise 2.2: ATM withdrawal simulator
current_balance = 5000.0
request_amount = float(input("Enter withdrawal amount: $"))

if request_amount <= current_balance:
    if request_amount % 100 == 0:
        current_balance -= request_amount
        print(f"Transaction successful! Your updated account balance is ${current_balance:.2f}")
    else:
        print("Transaction failed: Withdrawal amount must be a multiple of $100.")
else:
    print("Transaction failed: Insufficient account funds.")

# Exercise 2.3: Employee bonus calculation
service_years = int(input("Enter your total years of service: "))
rating = input("Enter your performance rating (Excellent / Good / Poor): ").strip().lower()

if service_years >= 2:
    if rating == "excellent":
        print("Bonus Eligibility: Approved for a 20% bonus!")
    elif rating == "good":
        print("Bonus Eligibility: Approved for a 10% bonus.")
    else:
        print("Bonus Eligibility: No bonus awarded for this rating tier.")
else:
    print("Bonus Eligibility: Minimum of 2 years of service required for bonus consideration.")


# Section 3: Multi-Way Selection (If-Elif-Else)

# Exercise 3.1: Academic letter grading
exam_score = float(input("Enter overall score percentage: "))
if exam_score >= 90:
    print("Letter Grade: A+")
elif exam_score >= 75:
    print("Letter Grade: A")
elif exam_score >= 60:
    print("Letter Grade: B")
else:
    print("Letter Grade: C")

# Exercise 3.2: Traffic light advisory
light_color = input("Current traffic signal (Red / Yellow / Green): ").strip().lower()
if light_color == "red":
    print("Action: Complete Stop!")
elif light_color == "yellow":
    print("Action: Caution - Prepare to stop.")
elif light_color == "green":
    print("Action: Clear to proceed!")
else:
    print("Notice: Unrecognized signal color entered.")

# Exercise 3.3: Weather outfit recommendation
outdoor_temp = float(input("Input current outdoor temperature in °C: "))
if outdoor_temp > 30:
    print("Weather alert: Quite hot outside. Recommend light clothing and plenty of water.")
elif outdoor_temp >= 15:
    print("Weather alert: Mild weather. A casual shirt or light sweater is sufficient.")
else:
    print("Weather alert: Cold temperature detected. Please wear a warm jacket.")


# Section 4: Logical Operators & Compound Expressions

# Exercise 4.1: User authentication check
valid_username = "admin"
valid_password = "secure123"

input_user = input("Account Username: ")
input_pass = input("Account Password: ")

if input_user == valid_username and input_pass == valid_password:
    print("Authentication: Access Granted.")
else:
    print("Authentication: Access Denied (Incorrect credentials provided).")

# Exercise 4.2: Loan evaluation system
good_credit_history = input("Do you maintain good credit? (yes/no): ").strip().lower() == "yes"
high_annual_income = input("Is your annual income in the upper tier? (yes/no): ").strip().lower() == "yes"

if good_credit_history and high_annual_income:
    print("Loan Decision: Fully Approved.")
elif good_credit_history or high_annual_income:
    print("Loan Decision: Conditional Approval (Co-signer required).")
else:
    print("Loan Decision: Application Rejected.")

# Exercise 4.3: Scholarship qualification
student_gpa = float(input("Please enter current GPA: "))
varsity_status = input("Currently on varsity athletics team? (yes/no): ").strip().lower() == "yes"

if student_gpa >= 3.8 or (student_gpa >= 3.2 and varsity_status):
    print("Scholarship Status: Congratulations, you qualify for the academic/athletic award!")
else:
    print("Scholarship Status: Requirements not met at this time.")


# Section 5: Functions & Scope Demonstrations

# Subtask 1: Parameterized function
def send_greeting(person_name):
    print(f"Greetings, {person_name}!")

# Subtask 2: Function with return value
def add_values(x, y):
    return x + y

# Subtask 3: Default argument usage
def display_welcome(user="Guest"):
    print(f"Welcome to the platform, {user}!")

# Subtask 4: Local vs Global scope
system_code = 100  # Global variable

def demonstrate_scope():
    local_code = 50  # Local variable
    print(f"[Scope Check] Global code value: {system_code}")
    print(f"[Scope Check] Local code value: {local_code}")

# --- Running Function Examples ---
print("\n--- Running Function Demonstrations ---")
send_greeting("Alex")

sum_val = add_values(15, 25)
print(f"Computed Sum: {sum_val}")

display_welcome()
display_welcome("Taylor")

demonstrate_scope()


# Section 6: Practical Mini-Applications

def evaluate_student_grade():
    try:
        points = float(input("Enter student points (0-100): "))
        if not (0 <= points <= 100):
            print("Error: Input must be within 0 to 100 range.")
            return

        if points >= 90:
            final_grade = "A+"
        elif points >= 80:
            final_grade = "A"
        elif points >= 70:
            final_grade = "B"
        elif points >= 60:
            final_grade = "C"
        else:
            final_grade = "Fail"
            
        print(f"Evaluated Grade: {final_grade}")
    except ValueError:
        print("Invalid input: Please enter numerical points.")

evaluate_student_grade()


def celsius_converter():
    try:
        c_val = float(input("Temperature in Celsius: "))
        f_val = (c_val * 9 / 5) + 32
        print(f"Converted Temperature: {f_val:.1f}°F")
    except ValueError:
        print("Invalid input: Numeric value required.")

celsius_converter()


def secure_login_portal():
    db_user = "admin"
    db_pass = "1234"
    
    print("\n--- System Login Portal ---")
    u_name = input("Enter username: ")
    p_word = input("Enter password: ")
    
    if u_name == db_user and p_word == db_pass:
        print("Result: Login Successful!")
    else:
        print("Result: Authentication Failed.")

secure_login_portal()


def compute_factorial(n):
    if n < 0:
        return "Error: Factorial is undefined for negative integers."
    elif n in (0, 1):
        return 1
    
    product = 1
    for idx in range(2, n + 1):
        product *= idx
    return product

# Factorial execution block
try:
    target_int = int(input("Enter whole number for factorial: "))
    result_fact = compute_factorial(target_int)
    print(f"Calculated Factorial: {result_fact}")
except ValueError:
    print("Invalid input: Please enter a valid integer.")
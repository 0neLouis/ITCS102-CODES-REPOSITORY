"""
ITCS102: Fundamentals of Computer Programming
Final Project: Python Fundamentals - Interactive Menu Program
John Louis J. Eroles | 026A-14508 | BSIT 1C
"""

import random


# ---------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------
def header(title):
    print()
    print("=" * 50)
    print(title.center(50))
    print("=" * 50)


def pause():
    input("\nPress Enter to continue...")


def ask_int(prompt, low, high):
    """Ask until the user enters a whole number from low to high."""
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
            continue
        if number < low or number > high:
            print(f"  Please choose a number from {low} to {high}.")
        else:
            return number


def ask_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a number.")


def show_lesson(title, explanation, code):
    """Show the explanation, the code, and then run the code."""
    header(title)
    print("\n--- EXPLANATION ---")
    print(explanation)
    print("\n--- CODE ---")
    print(code.strip())
    print("\n--- OUTPUT ---")
    try:
        exec(code, {})
    except Exception as e:
        print("Error:", e)
    pause()


TOPIC_INTROS = {
    "Print Statements": "print() controls what the program shows on the screen.",
    "Variables": "Variables store values so the program can reuse them.",
    "Operators": "Operators do math, compare values, and combine conditions.",
    "Conditionals": "Conditionals let the program make decisions.",
    "Loops": "Loops repeat code so you do not have to write it many times.",
    "Lists": "A list holds many values in one variable.",
    "Functions": "A function is a reusable block of code with a name.",
}


def topic_menu(name, lessons, activities):
    """Submenu: lessons, TRY IT activities, and a way back."""
    while True:
        header(name.upper())
        if name in TOPIC_INTROS:
            print(TOPIC_INTROS[name])
            print("-" * 50)
        for i in range(len(lessons)):
            print(f"{i + 1}. {lessons[i][0]}")
        for j in range(len(activities)):
            print(f"{len(lessons) + j + 1}. TRY IT: {activities[j][0]}")
        print("0. Back to main menu")

        total = len(lessons) + len(activities)
        choice = ask_int("\nChoose: ", 0, total)
        if choice == 0:
            return
        elif choice > len(lessons):
            activity = activities[choice - len(lessons) - 1]
            header("TRY IT: " + activity[0].upper())
            activity[1]()
            pause()
        else:
            lesson = lessons[choice - 1]
            show_lesson(lesson[0], lesson[1], lesson[2])


# ---------------------------------------------------------------
# Lessons: [title, explanation, code]
# ---------------------------------------------------------------
PRINT_LESSONS = [
    ["Basic print()",
     "print() shows text or numbers on the screen.\nText goes inside quotes. Numbers do not need quotes.",
     r'''print("Hello, World!")
print("I am learning Python")
print(2026)'''],
    ["sep and end",
     "sep sets what goes BETWEEN items (default: a space).\nend sets what goes at the END of the line (default: new line).",
     r'''print("A", "B", "C", sep="-")
print("Loading", end="...")
print("Done!")'''],
    ["f-strings",
     "An f-string puts variables inside text using { }.\nYou can do math inside the brackets, like {age + 1}.",
     r'''name = "Maria"
age = 19
print(f"{name} is {age} years old.")
print(f"Next year she will be {age + 1}.")'''],
    ["Escape characters",
     "Escape characters are special codes that start with a backslash (\\).\nThey let you add effects or print characters that are hard to type:\n  \\n   new line (like pressing Enter)\n  \\t   tab (a wide gap, good for columns)\n  \\\"   a double quote inside text\n  \\'   a single quote or apostrophe inside text\n  \\\\   one real backslash, like in a file path\nWithout them, a quote mark inside a string would end the string.",
     r'''print("Line 1\nLine 2")
print("Name:\tJuan")
print("She said \"Hi!\"")
print("It\'s sunny")
print("C:\\Users\\Juan")'''],
]

VARIABLE_LESSONS = [
    ["Creating variables",
     "A variable is a named box that stores a value.\nUse = to store a value. You can change it any time.",
     r'''city = "Lucena"
population = 278924
print(city)
print(population)
population = population + 1
print(population)'''],
    ["Data types",
     "Every value has a type: int (whole number), float (decimal),\nstr (text) and bool (True/False). type() shows the type.",
     r'''print(type(10))
print(type(3.14))
print(type("hello"))
print(type(True))'''],
    ["Type conversion",
     "int(), float() and str() change a value to another type.\ninput() always gives text, so convert it before doing math.",
     r'''text = "25"
number = int(text) + 5
print(number)
print(float(7))
print("Age: " + str(19))'''],
]

OPERATOR_LESSONS = [
    ["Arithmetic operators",
     "+ - * / ** do normal math. // gives the whole-number part\nof a division. % gives the remainder (17 % 5 = 2).",
     r'''a = 17
b = 5
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)'''],
    ["Comparison operators",
     "Comparisons give True or False. == checks if two values are\nequal (a single = stores a value).",
     r'''x = 10
y = 20
print(x == y)
print(x != y)
print(x < y)
print(x >= y)'''],
    ["Logical operators",
     "and = both must be True. or = at least one is True.\nnot = flips True and False.",
     r'''age = 20
has_id = True
print(age >= 18 and has_id)
print(age < 18 or has_id)
print(not has_id)'''],
]

CONDITIONAL_LESSONS = [
    ["if / else",
     "if runs its code only when the condition is True.\nOtherwise, the else code runs. Indentation is required.",
     r'''number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")'''],
    ["if / elif / else",
     "elif checks more conditions in order.\nOnly the FIRST True branch runs. else is the fallback.",
     r'''temp = 31
if temp >= 35:
    print("Very hot")
elif temp >= 28:
    print("Warm")
else:
    print("Cool")'''],
    ["Nested if",
     "A nested if is an if inside another if.\nThe inner one is only checked when the outer one is True.",
     r'''age = 20
has_license = True
if age >= 18:
    if has_license:
        print("You may drive")
    else:
        print("Get a license first")
else:
    print("Too young")'''],
]

LOOP_LESSONS = [
    ["for loop",
     "A for loop repeats code for each item in a sequence.\nrange(1, 6) gives 1 to 5 (the end number is not included).",
     r'''for i in range(1, 6):
    print("Round", i)'''],
    ["while loop",
     "A while loop repeats as long as its condition is True.\nSomething inside must change the condition, or it never ends.",
     r'''count = 3
while count > 0:
    print(count)
    count -= 1
print("Liftoff!")'''],
    ["break and continue",
     "break stops the loop completely.\ncontinue skips to the next round.",
     r'''for n in range(1, 10):
    if n == 3:
        continue
    if n == 7:
        break
    print(n)'''],
    ["Nested loops",
     "A loop inside a loop. The inner loop runs fully for every\nround of the outer loop (rows and columns).",
     r'''for row in range(3):
    for col in range(5):
        print("*", end=" ")
    print()'''],
]

LIST_LESSONS = [
    ["Creating and accessing",
     "A list stores many items in [ ]. Index numbers start at 0.\n[-1] is the last item. len() gives the number of items.",
     r'''fruits = ["apple", "mango", "grapes"]
print(fruits)
print(fruits[0])
print(fruits[-1])
print(len(fruits))'''],
    ["Adding and removing",
     "append() adds at the end, insert() adds at a position,\nremove() deletes by value, pop() removes the last item.",
     r'''nums = [10, 20, 30]
nums.append(40)
nums.insert(0, 5)
print(nums)
nums.remove(20)
print(nums)
print(nums.pop())'''],
    ["Looping through a list",
     "A for loop can visit every item in a list, one by one.",
     r'''colors = ["red", "green", "blue"]
for c in colors:
    print("I like", c)'''],
]

FUNCTION_LESSONS = [
    ["Defining a function",
     "def creates a function. Calling it by name runs its code.\nFunctions let you reuse code instead of rewriting it.",
     r'''def greet():
    print("Hello from a function!")

greet()
greet()'''],
    ["Parameters and return",
     "Parameters pass values IN to a function.\nreturn sends a result back OUT.",
     r'''def add(a, b):
    return a + b

result = add(4, 6)
print(result)'''],
    ["Default parameters",
     "A default value is used when no value is given.\nwelcome() uses \"Student\". welcome(\"Pedro\") uses Pedro.",
     r'''def welcome(name="Student"):
    print("Welcome,", name)

welcome()
welcome("Pedro")'''],
    ["Factorial example",
     "5! means 5 x 4 x 3 x 2 x 1 = 120.\nThe function uses a loop to multiply and returns the result.",
     r'''def factorial(number):
    answer = 1
    for value in range(1, number + 1):
        answer *= value
    return answer

print(factorial(5))
print(factorial(3))'''],
]


# ---------------------------------------------------------------
# TRY IT activities (one per topic)
# ---------------------------------------------------------------
def try_print():
    print("Let's make a name card.\n")
    name = input("Your name: ")
    course = input("Your course: ")
    hobby = input("Your hobby: ")
    rows = [f"Name  : {name}", f"Course: {course}", f"Hobby : {hobby}"]
    width = 0
    for r in rows:
        if len(r) > width:
            width = len(r)
    print()
    print("+" + "-" * (width + 2) + "+")
    for r in rows:
        print("| " + r.ljust(width) + " |")
    print("+" + "-" * (width + 2) + "+")


def try_variables():
    print("Age calculator\n")
    name = input("Your name: ")
    age = ask_int("Your age: ", 1, 120)
    print(f"\nHello {name}! In 10 years you will be {age + 10}.")
    print(f"You have lived about {age * 365} days.")


def try_operators():
    print("Calculator\n")
    a = ask_float("First number : ")
    b = ask_float("Second number: ")
    print(f"\n{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    if b == 0:
        print("Cannot divide by zero, so /, // and % are skipped.")
    else:
        print(f"{a} / {b} = {a / b}")
        print(f"{a} // {b} = {a // b}")
        print(f"{a} % {b} = {a % b}")


def try_conditionals():
    print("Grade checker\n")
    grade = ask_float("Enter your grade (0-100): ")
    while grade < 0 or grade > 100:
        print("  Grade must be from 0 to 100.")
        grade = ask_float("Enter your grade (0-100): ")
    rounded = int(grade + 0.5)  # .5 and above rounds up
    print(f"Your grade: {grade}  ->  Rounded grade: {rounded}")
    if rounded >= 98:
        print("Passed - With HIGHEST HONORS")
    elif rounded >= 95:
        print("Passed - With HIGH HONORS")
    elif rounded >= 90:
        print("Passed - With HONORS")
    elif rounded >= 75:
        print("Passed")
    else:
        print("Failed")


def try_loops():
    print("Multiplication table\n")
    n = ask_int("Which number? ", 1, 1000)
    rows = ask_int("How many rows (1-20)? ", 1, 20)
    print()
    for i in range(1, rows + 1):
        print(f"{n} x {i} = {n * i}")


def try_lists():
    print("Build your own list. Type 'done' when finished.\n")
    items = []
    while True:
        item = input("Item: ").strip()
        if item.lower() == "done":
            break
        if item != "":
            items.append(item)
    if len(items) == 0:
        print("Your list is empty.")
    else:
        print("\nYour list  :", items)
        print("Item count :", len(items))
        print("Sorted     :", sorted(items))


# ---------------------------------------------------------------
# Advanced activities
# ---------------------------------------------------------------
def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer == "y" or answer == "yes":
            return True
        if answer == "n" or answer == "no":
            return False
        print("  Please type y or n.")


def loan_evaluator():
    print("Loan Evaluator - find out if you qualify and your interest rate.\n")
    age = ask_int("Age: ", 1, 120)
    employed = ask_yes_no("Currently employed?")
    credit = ask_int("Credit score (300-850): ", 300, 850)
    income = ask_float("Yearly income (PHP): ")
    collateral = ask_yes_no("Do you have collateral?")
    print()

    # Step 1: baseline requirements
    if age < 21 or age >= 60:
        print("REJECTED: Applicants must be 21 to 59 years old.")
    elif not employed:
        print("REJECTED: Applicants must be employed.")
    else:
        print("You passed the baseline requirements.")
        # Step 2: credit score decides the path (nested conditionals)
        if credit >= 750:
            if income >= 100000:
                rate = 4.5
            else:
                rate = 5.0
            print(f"APPROVED: Excellent credit. Interest rate = {rate}%")
        elif credit >= 600:
            if collateral:
                print("APPROVED: Fair credit with collateral. Interest rate = 7.0%")
            elif income >= 40000:
                print("APPROVED: Fair credit, no collateral. Interest rate = 9.5%")
            else:
                print("REJECTED: Fair credit but no collateral and low income.")
        else:
            print("REJECTED: Credit score is too low.")


def shipping_fee():
    print("Shipping Fee Calculator\n")
    sender = input("Sender name: ")
    item = input("Item: ")
    weight = ask_float("Weight (kg): ")
    distance = ask_float("Distance (km): ")
    express = ask_yes_no("Express delivery?")
    international = ask_yes_no("International?")

    base = weight * 2.5 + distance * 0.15
    if distance <= 100 and weight <= 2 and not express and not international:
        fee = 0
        reason = "Free shipping (short distance, light parcel)"
    elif international and express:
        fee = base * 0.4 + 50
        reason = "International + express"
    elif international:
        fee = base * 0.25 + 30
        reason = "International"
    elif express:
        fee = base * 0.2 + 25
        reason = "Express"
    elif distance > 1000 or weight > 30:
        fee = 30
        reason = "Long distance or heavy parcel"
    else:
        fee = 0
        reason = "Standard delivery"

    print(f"\nSender: {sender} | Item: {item}")
    print(f"Weight: {weight} kg | Distance: {distance} km")
    print(f"Rule applied : {reason}")
    print(f"Base price   : PHP {base:.2f}")
    print(f"Shipping fee : PHP {fee:.2f}")
    print(f"TOTAL        : PHP {base + fee:.2f}")


def pattern_drawer():
    print("1. Triangle        2. Inverted triangle   3. Pyramid")
    print("4. Hollow box      5. Diamond             6. Floyd's triangle")
    print("7. X pattern")
    shape = ask_int("Choose a pattern: ", 1, 7)
    size = ask_int("Size (2-15): ", 2, 15)
    symbol = "*"
    if shape != 6:
        text = input("Symbol (press Enter for *): ").strip()
        if text != "":
            symbol = text[0]
    print()
    if shape == 1:
        for i in range(1, size + 1):
            print(symbol * i)
    elif shape == 2:
        for i in range(size, 0, -1):
            print(symbol * i)
    elif shape == 3:
        for i in range(1, size + 1):
            print(" " * (size - i) + symbol * (2 * i - 1))
    elif shape == 4:
        for row in range(size):
            if row == 0 or row == size - 1:
                print(symbol * size)
            else:
                print(symbol + " " * (size - 2) + symbol)
    elif shape == 5:
        for i in range(1, size + 1):
            print(" " * (size - i) + symbol * (2 * i - 1))
        for i in range(size - 1, 0, -1):
            print(" " * (size - i) + symbol * (2 * i - 1))
    elif shape == 6:
        number = 1
        for row in range(1, size + 1):
            for _ in range(row):
                print(f"{number:>3}", end="")
                number += 1
            print()
    else:
        for row in range(size):
            for col in range(size):
                if row == col or row + col == size - 1:
                    print(symbol, end=" ")
                else:
                    print(" ", end=" ")
            print()


def jeepney():
    print("Jeepney Simulator: you are the driver and the conductor.")
    print("The jeepney has 6 seats and the fare is PHP 13 per passenger.\n")
    seats = 6
    fare = 13
    route = ["Terminal", "Perez Park", "Pacific Mall"]
    passengers = []
    earnings = 0
    while True:
        print(f"\nRoute: {' -> '.join(route)}")
        print(f"On board ({len(passengers)}/{seats}): {passengers}")
        print("1. Passenger boards       2. Priority passenger (front seat)")
        print("3. 'Para po!' (name)      4. Last passenger gets off")
        print("5. First passenger gets off  6. Show seat numbers")
        print("7. Reverse the route      0. End the trip")
        choice = ask_int("Choose: ", 0, 7)

        if choice == 0:
            print(f"\nTrip finished! Total earnings: PHP {earnings}")
            return
        elif choice == 1 or choice == 2:
            if len(passengers) == seats:
                print("Puno na po! The jeepney is full.")
                continue
            name = input("Passenger name: ").strip()
            if name == "":
                print("Name cannot be empty.")
                continue
            if choice == 1:
                passengers.append(name)
            else:
                passengers.insert(0, name)
            earnings += fare
            print(f"{name} boarded and paid PHP {fare}.")
        elif choice == 3:
            name = input("Who says 'Para po'? ").strip()
            if name in passengers:
                passengers.remove(name)
                print(f"{name} got off. Ingat po!")
            else:
                print(f"{name} is not on this jeepney.")
        elif choice == 4 or choice == 5:
            if len(passengers) == 0:
                print("The jeepney is empty.")
            elif choice == 4:
                print(f"{passengers.pop()} got off at the back.")
            else:
                print(f"{passengers.pop(0)} got off at the front.")
        elif choice == 6:
            if len(passengers) == 0:
                print("All seats are empty.")
            for i in range(len(passengers)):
                print(f"  Seat {i + 1}: {passengers[i]}")
        else:
            route.reverse()
            print("The jeepney is now going the other way.")


COMMAND_REFERENCE = [
    ["print() and input()", [
        "print('Hi')              show text",
        "print(a, b, sep='-')     change the separator",
        "print('x', end='')       do not start a new line",
        "name = input('Name: ')   read text from the user",
        "f'{name} is {age}'       f-string formatting",
        "f'{x:.2f}'               show 2 decimal places"]],
    ["Data types and conversion", [
        "int('5')     -> 5         float('2.5') -> 2.5",
        "str(10)      -> '10'      bool(0)      -> False",
        "type(x)      tells you the data type of x"]],
    ["Operators", [
        "+  -  *  /     add, subtract, multiply, divide",
        "//             floor division (whole part)",
        "%              remainder",
        "**             power",
        "== != < > <= >=   comparisons (give True or False)",
        "and  or  not   logical operators",
        "+=  -=  *=  /=   compound assignment"]],
    ["Conditionals", [
        "if condition:",
        "    ...",
        "elif other_condition:",
        "    ...",
        "else:",
        "    ..."]],
    ["Loops", [
        "for i in range(5):        0,1,2,3,4",
        "for i in range(1, 6):     1,2,3,4,5",
        "for i in range(10, 0, -2): counts down by 2",
        "while condition:          repeat while True",
        "break                     leave the loop",
        "continue                  skip to the next round"]],
    ["String methods", [
        "s.upper()   s.lower()   s.capitalize()",
        "s.strip()          remove spaces at both ends",
        "s.replace(a, b)    swap text",
        "s.isdigit()  s.isalpha()  s.isupper()",
        "s.ljust(10)        pad on the right",
        "len(s)             number of characters",
        "s[0]  s[-1]  s[1:4]   indexing and slicing"]],
    ["List methods", [
        "lst.append(x)       add to the end",
        "lst.insert(i, x)    add at position i",
        "lst.remove(x)       delete the first x",
        "lst.pop()           remove and return the last item",
        "lst.pop(0)          remove and return the first item",
        "lst.reverse()       reverse in place",
        "lst.index(x)        position of x",
        "sorted(lst)         a new sorted list",
        "len(lst) sum(lst) min(lst) max(lst)"]],
    ["Functions", [
        "def add(a, b=0):",
        "    return a + b",
        "",
        "result = add(3, 4)    call the function"]],
    ["Error handling", [
        "try:",
        "    n = int(input('Number: '))",
        "except ValueError:",
        "    print('Not a number!')"]],
    ["random module", [
        "import random",
        "random.randint(1, 10)       random whole number",
        "random.choice(my_list)      random item from a list"]],
]


def command_reference():
    while True:
        header("PYTHON COMMAND REFERENCE")
        for i in range(len(COMMAND_REFERENCE)):
            print(f"{i + 1}. {COMMAND_REFERENCE[i][0]}")
        print("0. Back to main menu")
        choice = ask_int("\nChoose: ", 0, len(COMMAND_REFERENCE))
        if choice == 0:
            return
        section = COMMAND_REFERENCE[choice - 1]
        header(section[0].upper())
        for row in section[1]:
            print(row)
        pause()


# ---------------------------------------------------------------
# Run your own program
# ---------------------------------------------------------------
def run_own_program():
    header("RUN YOUR OWN PROGRAM")
    print("Type your code line by line (indent with 4 spaces).")
    print("Type RUN to execute it, or CANCEL to go back.\n")
    lines = []
    while True:
        text = input(">>> " if len(lines) == 0 else "... ")
        command = text.strip().upper()
        if command == "CANCEL":
            return
        if command == "RUN":
            break
        lines.append(text)
    code = "\n".join(lines)
    if code.strip() == "":
        print("No code entered.")
        pause()
        return
    print("\n--- OUTPUT ---")
    try:
        exec(compile(code, "<your_program>", "exec"), {})
    except SyntaxError as e:
        print(f"SyntaxError on line {e.lineno}: {e.msg}")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
    print("--- END OUTPUT ---")
    pause()


# ---------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------
def main():
    print("=" * 50)
    print("PYTHON FUNDAMENTALS".center(50))
    print("ITCS102: Fundamentals of Computer Programming".center(50))
    print("John Louis J. Eroles | 026A-14508 | BSIT 1C".center(50))
    print("=" * 50)
    name = input("\nWhat should we call you? ").strip()
    if name == "":
        name = "Learner"
    print(f"\nHello, {name}! Let's learn Python.")

    while True:
        header("MAIN MENU")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Python Command Reference")
        print("9. Run Your Own Python Program")
        print("0. Exit")

        choice = ask_int("\nChoose: ", 0, 9)
        if choice == 0:
            print(f"\nThank you for learning with us, {name}. Goodbye!")
            break
        elif choice == 1:
            topic_menu("Print Statements", PRINT_LESSONS,
                       [["Name Card", try_print]])
        elif choice == 2:
            topic_menu("Variables", VARIABLE_LESSONS,
                       [["Age Calculator", try_variables]])
        elif choice == 3:
            topic_menu("Operators", OPERATOR_LESSONS,
                       [["Calculator", try_operators]])
        elif choice == 4:
            topic_menu("Conditionals", CONDITIONAL_LESSONS,
                       [["Grade Checker", try_conditionals],
                        ["Loan Evaluator", loan_evaluator],
                        ["Shipping Fee Calculator", shipping_fee]])
        elif choice == 5:
            topic_menu("Loops", LOOP_LESSONS,
                       [["Multiplication Table", try_loops],
                        ["Pattern Drawer", pattern_drawer]])
        elif choice == 6:
            topic_menu("Lists", LIST_LESSONS,
                       [["Build Your List", try_lists],
                        ["Jeepney Simulator", jeepney]])
        elif choice == 7:
            topic_menu("Functions", FUNCTION_LESSONS, [])
        elif choice == 8:
            command_reference()
        else:
            run_own_program()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram closed. Goodbye!")

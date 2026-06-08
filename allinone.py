#csv file
import csv
while True:
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    country = input("Enter your country: ")
    with open("note.csv", "a") as file:
        writer = csv.writer(file)
        writer.writerow([name, age, country])
    with open("note.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
            
#csv file end


#ttk style rounded button
from tkinter import *
from tkinter import ttk

window = Tk()

style = ttk.Style()
style.configure("Rounded.TButton",
                font=("Arial", 10),
                foreground="black",
                background="lightblue",
                padding=10,
                relief="flat")

btn = ttk.Button(window, text="Rounded", style="Rounded.TButton")
btn.pack(pady=20)

window.mainloop()
#rounded button end

#listbox
import tkinter as tk

window = tk.Tk()
window.title("App")
window.config(bg="white")

tk.Label(window, text="Select your language", bg="white", fg="black").pack(pady=5)

listbox = tk.Listbox(window, height=5, selectmode=tk.SINGLE, bd=1, relief="solid")
languages = ["Python", "Java", "Javascript", "C++", "C"]
for lang in languages:
    listbox.insert(tk.END, lang)
listbox.pack()

output = tk.Label(window, text="", bg="white", fg="black")
output.pack(pady=5)

def selection():
    selected = listbox.curselection()
    if selected:
        selected_item = listbox.get(selected[0])
        output.config(text=f"You selected {selected_item}")
    else:
        output.config(text=f"You selected none")
        
tk.Button(window, text="Result", bg="green", fg="black", width=5, command=selection).pack(pady=5)

window.mainloop()

#listbox_end


#tkinter messagebox
import tkinter as tk
from tkinter import messagebox

# Create window
window = tk.Tk()
window.title("Skill Checker")
window.config(bg="white", padx=20, pady=20)

# Label
tk.Label(window, text="Enter your Name:", font=("Arial", 12), bg="white").pack()
name_entry = tk.Entry(window, width=25)
name_entry.pack(pady=5)

# Checkbutton variables
python_var = tk.IntVar()
java_var = tk.IntVar()
cpp_var = tk.IntVar()

# Skill checkboxes
tk.Label(window, text="Select your skills:", font=("Arial", 12), bg="white").pack(pady=(10, 5))
tk.Checkbutton(window, text="Python", variable=python_var, bg="white").pack()
tk.Checkbutton(window, text="Java", variable=java_var, bg="white").pack()
tk.Checkbutton(window, text="C++", variable=cpp_var, bg="white").pack()

# Show skills function
def show_skills():
    name = name_entry.get()
    skills = []
    if python_var.get():
        skills.append("Python")
    if java_var.get():
        skills.append("Java")
    if cpp_var.get():
        skills.append("C++")
    
    if name.strip() == "":
        messagebox.showwarning("Missing Name", "Please enter your name!")
        return

    if not skills:
        messagebox.showinfo("No Skills Selected", f"{name}, you haven't selected any skills.")
    else:
        messagebox.showinfo("Skills Selected", f"{name}, you selected: {', '.join(skills)}")

# Submit button
tk.Button(window, text="Submit", command=show_skills, bg="green", fg="white").pack(pady=10)

window.mainloop()

#end tkinter messagebox


#tkinter buttons
import tkinter as tk

window = tk.Tk()
window.title("Checkbutton and Radiobutton")
window.config(bg="White")

tk.Label(window, text="Checkbutton", bg="white", fg="black", font=("Arial", 12)).pack(pady=5)

interstellar = tk.IntVar()
pk = tk.IntVar()
jawaan = tk.IntVar()
idiots = tk.IntVar()

tk.Checkbutton(window, text="Interstellar", variable = interstellar, bg="white", fg="black", width=10).pack()
tk.Checkbutton(window, text="PK", variable=pk, bg="white", fg="black", width=10).pack()
tk.Checkbutton(window, text="Jawaan", variable=jawaan, bg="white", fg="black", width=10).pack()
tk.Checkbutton(window, text="3 idiots", variable=idiots, bg="white", fg="black", width=10).pack()

output = tk.Label(window, text="", bg="white", fg="black", font=("Arial", 13), wrap=1000)
output.pack(pady=5)

def check():
    checked = []
    if interstellar.get(): checked.append("Interstellar")
    if pk.get(): checked.append("PK")
    if jawaan.get(): checked.append("Jawaan")
    if idiots.get(): checked.append("3 idiots")
    
    check = ", ".join(checked) if checked else "None"
    output.config(text=f"Movies: {check}")
    
tk.Button(window, text="See List", bg="black", fg="white", width=10,  command=check).pack(pady=5)

#Radiobuttons
tk.Label(window, text="choose one", bg="white", fg="black", font=("Arial", 12)).pack(pady=5)

film = tk.StringVar(value="Interstellar")
tk.Radiobutton(window, text="Interstellar", variable=film, value="Interstellar", bg="white", fg="black", width=10).pack()
tk.Radiobutton(window, text="PK", variable=film, value="PK", bg="white", fg="black", width=10).pack()
tk.Radiobutton(window, text="Jawaan", variable=film, value="Jawaan", bg="white", fg="black", width=10).pack()
tk.Radiobutton(window, text="3 idiots", variable=film, value="3 idiots", bg="white", fg="black", width=10).pack()

result = tk.Label(window, text="", bg="white", fg="black", font=("Arial", 12))
result.pack(pady=5)

def radio():
    result.config(text=f"Movie: {film.get()}")
    
tk.Button(window, text="Click Me", bg="black", fg="white", width=10, command= radio).pack(pady=5)

tk.Label(window, text="Select", bg="white", fg="black", font=("Arial",  12)).pack(pady=5)

movie = tk.StringVar(value="Interstellar")
movies = ["Interstellar", "Endgame", "Infinity War", "Ironman", "Civil War"]
movie_dropdown = tk.OptionMenu(window, movie, *movies)
movie_dropdown.pack(pady=5)

answer = tk.Label(window, text="", font=("Arial", 12))
answer.pack(pady=5)

def movie_tool():
    answer.config(text=f"Fav- Movie: {movie.get()}")
    
tk.Button(window, text="Movie", bg="Black", fg="white", width=10, command=movie_tool).pack(pady=5)

window.mainloop()

#tkinter buttons end


from datetime import datetime
import os

class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance_file = f"{owner.lower()}_balance.txt"
        self.transaction_file = f"{owner.lower()}_transactions.txt"
        self.balance = self._load_balance()

    def _load_balance(self):
        if os.path.exists(self.balance_file):
            with open(self.balance_file, "r") as file:
                return float(file.read())
        return 0.0

    def _save_balance(self):
        with open(self.balance_file, "w") as file:
            file.write(str(self.balance))

    def log_transaction(self, message):
        current_time = datetime.now().strftime("%d-%m-%Y %H:%M")
        with open(self.transaction_file, "a") as file:
            file.write(f"{message} at [{current_time}]\n")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self._save_balance()
            self.log_transaction(f"Deposited: ₹{amount}")
            print("✅ Successfully Deposited.")
        else:
            print("❌ Invalid Amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self._save_balance()
            self.log_transaction(f"Withdrawn: ₹{amount}")
            print("✅ Successfully Withdrawn.")
        else:
            print("❌ Invalid or Insufficient Amount.")

    def show_balance(self):
        print(f"\n💼 Account Holder: {self.owner}")
        print(f"💰 Current Balance: ₹{self.balance}\n")

    def show_transactions(self):
        if os.path.exists(self.transaction_file):
            with open(self.transaction_file, "r") as file:
                lines = file.readlines()
                if lines:
                    print("\n📜 Transaction History:")
                    for i, line in enumerate(lines, 1):
                        print(f"{i}. {line.strip()}")
                else:
                    print("No transactions yet.")
        else:
            print("Transaction file doesn't exist.")

# ==== Main Program ====

user_name = input("Enter your name: ")
print(f"👋 Hello, {user_name}!")
password = ''

while password != 'initiate':
    password = input("Enter the password: ")

account = BankAccount(user_name)

while True:
    choice = input('''\n🔘 What would you like to do?
1. Check Current Balance
2. See Transaction History
3. Deposit Amount
4. Withdraw Amount
5. Exit
Enter (1–5): ''')

    if choice == '1':
        account.show_balance()

    elif choice == '2':
        account.show_transactions()

    elif choice == '3':
        try:
            amount = float(input("Enter deposit amount: ₹"))
            account.deposit(amount)
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == '4':
        try:
            amount = float(input("Enter withdrawal amount: ₹"))
            account.withdraw(amount)
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == '5':
        print("👋 Visit Again!")
        break

    else:
        print("❌ Invalid input. Please try again.")


# Expense Tracker with Categories
print("1. Add Expense")
print("2. Remove Expense")
print("3. View Total Expenses")
print("4. Show Total by Category")
print("5. Exit")

expenses = []

while True:
    choice = input("Enter your preference: ")

    if choice == '1':
        amount = int(input("Enter expense amount: "))
        category = input("Enter category (food/transport/other): ").lower()
        expenses.append({"amount": amount, "category": category})
        print("Added successfully!\n")

    elif choice == '2':
        if not expenses:
            print("No expenses to remove.\n")
            continue
        print("Your expenses:")
        for idx, exp in enumerate(expenses):
            print(f"{idx + 1}. ₹{exp['amount']} for {exp['category']}")
        to_remove = int(input("Enter the number to remove: "))
        if 1 <= to_remove <= len(expenses):
            removed = expenses.pop(to_remove - 1)
            print(f"Removed ₹{removed['amount']} for {removed['category']}\n")
        else:
            print("Invalid selection.\n")

    elif choice == '3':
        if not expenses:
            print("No expenses recorded.\n")
        else:
            total = sum(exp["amount"] for exp in expenses)
            print("All expenses:")
            for exp in expenses:
                print(f"- ₹{exp['amount']} for {exp['category']}")
            print(f"Total expenses: ₹{total}\n")

    elif choice == '4':
        if not expenses:
            print("No expenses to categorize.\n")
            continue
        category_totals = {}
        for exp in expenses:
            cat = exp['category']
            category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
        print("Total by category:")
        for cat, amt in category_totals.items():
            print(f"- {cat.capitalize()}: ₹{amt}")
        print()

    elif choice == '5':
        print("Exiting... See you next time!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 5.\n")


#tkinter1
import tkinter as tk

# Create main window
window = tk.Tk()
window.title("Welcome App")
window.geometry("350x150")

# Entry Label
name_label = tk.Label(window, text="Enter your name:")
name_label.pack(pady=5)

# Entry widget (text box)
name_entry = tk.Entry(window)
name_entry.pack(pady=5)

# Output label
output_label = tk.Label(window, text="", font=("Arial", 12))
output_label.pack(pady=10)

# Button function
def greet_user():
    name = name_entry.get()  # Get text from Entry
    output_label.config(text=f"Welcome, {name}!")  # Update label text

# Button to trigger greeting
greet_button = tk.Button(window, text="Greet Me", command=greet_user)
greet_button.pack()

# Run the app
window.mainloop()


#tkinter
import tkinter as tk

window = tk.Tk()
window.title("This is my first app")
window.geometry("300x100")

label = tk.Label(window, text="ChatGPT", font=("serif", 15))
label.pack(pady=10)

button = tk.Button(window, text="Click Here", command = lambda: print("The Button Has Been Clicked"))
button.pack()

window.mainloop()



#inheritence
class Movie:
    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    def __str__(self):
        return f"{self.name} - {self.duration} mins"

    def __add__(self, other):
        combined_name = f"{self.name} & {other.name}"
        combined_duration = self.duration + other.duration
        return Movie(combined_name, combined_duration)

    def __len__(self):
        return int(self.duration)


# Create two movie objects to test
m1 = Movie("Inception", 148)
m2 = Movie("Interstellar", 169)

print(m1)               # Inception - 148 mins
print(len(m2))          # 169
combo = m1 + m2
print(combo)            # Inception & Interstellar - 317 mins
print(len(combo))       # 317

#bankaccount
from datetime import datetime
import os

class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance_file = f"{owner.lower()}_balance.txt"
        self.transaction_file = f"{owner.lower()}_transactions.txt"
        self.balance = self._load_balance()

    def _load_balance(self):
        if os.path.exists(self.balance_file):
            with open(self.balance_file, "r") as file:
                return float(file.read())
        return 0.0

    def _save_balance(self):
        with open(self.balance_file, "w") as file:
            file.write(str(self.balance))

    def log_transaction(self, message):
        current_time = datetime.now().strftime("%d-%m-%Y %H:%M")
        with open(self.transaction_file, "a") as file:
            file.write(f"{message} at [{current_time}]\n")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self._save_balance()
            self.log_transaction(f"Deposited: ₹{amount}")
            print("✅ Successfully Deposited.")
        else:
            print("❌ Invalid Amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self._save_balance()
            self.log_transaction(f"Withdrawn: ₹{amount}")
            print("✅ Successfully Withdrawn.")
        else:
            print("❌ Invalid or Insufficient Amount.")

    def show_balance(self):
        print(f"\n💼 Account Holder: {self.owner}")
        print(f"💰 Current Balance: ₹{self.balance}\n")

    def show_transactions(self):
        if os.path.exists(self.transaction_file):
            with open(self.transaction_file, "r") as file:
                lines = file.readlines()
                if lines:
                    print("\n📜 Transaction History:")
                    for i, line in enumerate(lines, 1):
                        print(f"{i}. {line.strip()}")
                else:
                    print("No transactions yet.")
        else:
            print("Transaction file doesn't exist.")

# ==== Main Program ====

user_name = input("Enter your name: ")
print(f"👋 Hello, {user_name}!")
password = ''

while password != 'initiate':
    password = input("Enter the password: ")

account = BankAccount(user_name)

while True:
    choice = input('''\n🔘 What would you like to do?
1. Check Current Balance
2. See Transaction History
3. Deposit Amount
4. Withdraw Amount
5. Exit
Enter (1–5): ''')

    if choice == '1':
        account.show_balance()

    elif choice == '2':
        account.show_transactions()

    elif choice == '3':
        try:
            amount = float(input("Enter deposit amount: ₹"))
            account.deposit(amount)
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == '4':
        try:
            amount = float(input("Enter withdrawal amount: ₹"))
            account.withdraw(amount)
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == '5':
        print("👋 Visit Again!")
        break

    else:
        print("❌ Invalid input. Please try again.")



#to do list
from datetime import datetime
def user_menu():
    print('''\n1. See Taskl List
2. Add Task
3. Remove all the tasks
4. Exit''')

def user_list():
    try:
        with open("todolist.txt", "r") as file:
            content = file.readlines()
            if content:
                for index, task in enumerate(content, start = 1):
                    print(f"{index}. {task.strip()}")
            else:
                print("Task not found")
    except FileNotFoundError:
        print("File not found")
        
password = ''
while password != 'entry':
    password = input("Enter the password: ")
while password == 'entry':
    user_menu()
    user_input = input("Enter your preference: ")
    if user_input == '1':
        user_list()
    elif user_input == '2':
        add_task = input("Add More Task: ").lower()
        current_time = datetime.now().strftime("%d/%m/%Y %H:%M")
        with open("todolist.txt", "a") as file:
            file.write(f"{add_task} [{current_time}]\n")
        print("Task Added Sucessfully")
    elif user_input == '3':
        open("todolist.txt", "w").close()
        print("Each task from the task list has been removed")
    elif user_input == '4':
        print("Visit Again")
        break
    else:
        print("Invalid User Input")

#currenttime
from datetime import datetime
currenttime = datetime.now().strftime("%d-%m-%Y %H:%M")
print(currenttime)

#use of *args
def list_items(*items):
    for index, item in enumerate(items, start=1):
        print(f"{index}. {item}")
list_items("milk", "bread", "eggs")

#method one
file = open("untitled.txt", "r")
content = file.read()
file.close()
print(content)

#method two
with open("untitled.txt", "r") as file:
    content = file.read()
    print(content)
    
#method three
with open("untitled.txt", "r") as file:
    for line in file:
        print(line.strip())
        
#application of append
fruits = ['Apple', 'Orange', 'Papaya']
fruits.append('Guava')
fruits.remove('Papaya')
fruits.pop(0)
for fruit in fruits:
    print(fruit)
    
#P1
items = [ ]
while True:
    user_input = input("Enter: ")
    if user_input == "stop":
        print(items)
        break
    items.append(user_input)
    print(items)
    
#P2
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# Create a new list with only odd numbers
odd_numbers = []
for num in numbers:
    if num % 2 != 0:
        odd_numbers.append(num)
print("Odd numbers:", odd_numbers)

#max num finder
p = int(input("Enter number one: "))
q = int(input("Enter number two: "))
r = int(input("Enter number three: "))
nums = [p, q, r]
max = nums[0]
for num in nums:
    if num > max:
        max = num
print(max)

#password checker
password = ''
while password != 'true':
    password = input("Password: ")
print("Correct")

#summation
count = 0
num = 1
while num <= 100:
    count += num
    num += 1
print(count)

#for loops
for a in range(10):
    print(a)
    
#while count
count = 0
while count < 10:
    count += 1
    print(count)
    
#product of evens
def product_of_evens(numbers):
    total = 1
    found_even = False
    
    for num in numbers:
        if num % 2 == 0:
            total *= num
            found_even = True

    if found_even:
        return total
    else:
        return 1

p = int(input("Write num1: "))
q = int(input("Write num2: "))
r = int(input("Write num3: "))
user_list = (p, q, r)
print("Product of evens:", product_of_evens(user_list))

#count consonants
def count_consonants(sentence):
    count = 0
    list = ('a', 'e', 'i', 'o', 'u')
    for letter in sentence.lower():
        if letter not in list:
            count += 1
    return count
user_input = input("Write your favourite sentence: ")
print(count_consonants(user_input))


#number game
import random

print("Welcome to the game of luck")
print("Get ready")
a = int(input("Max Number: "))
print(f"I'm thinking of a number between 1 and {a}")
secret_number = random.randint(1, a)
attempts = 0
while True:
    guess = int(input("Guess the number: "))
    attempts += 1
    
    if guess < secret_number:
        print("too low")
    elif guess > secret_number:
        print("too high")
    elif guess == secret_number:
        user = int(input("Correct, would you like to continue then type 1 otherwise type anyother digit"))
        if user == 1:
            continue
        else:
            break
    else:
        break
        
        
#calculator
p = int(input("Write your first number: "))
q = int(input("Write your second number: "))

def add(a, b):
    return a + b
    
def subtract(a, b):
    return a - b
    
def multiply(a, b):
    return a * b
    
def divide(a, b):
    return a / b
    
def square(a, b):
    return a ** 2, b ** 2
    
def cube(a, b):
    return a ** 3, b ** 3

while True: 
    
 print("1. Addition")
 print("2. Subtraction")
 print("3. Multiplication")
 print("4. Division")
 print("5. Wanna dive into powers")
 print("6. Exit")


 selection = int(input("Select anyone of your interest: "))


 if selection == 1:
    print(add(p, q))
 elif selection == 2:
    print(subtract(p, q))
 elif selection == 3:
    print(multiply(p, q))
 elif selection == 4:
    print(divide(p, q))
 elif selection == 5:
    user = int(input("You are interested in square(1) or cube(2): "))
    if user == 1:
        print(square(p, q))
    elif user == 2:
        print(cube(p, q))
 elif selection == 6:
     break
 else:
    print("error")
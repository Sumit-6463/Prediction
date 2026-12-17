8 #########################

# i)   To design a Login Page

# Code-

import tkinter as tk
from tkinter import messagebox
def login():
   username = user_entry.get()
   password = pass_entry.get()
   if username == "admin" and password == "1234":
       messagebox.showinfo("Login", "Login Successful")
   else:
       messagebox.showerror("Login", "Invalid username or password")
def clear():
   user_entry.delete(0, tk.END)
   pass_entry.delete(0, tk.END)
root = tk.Tk()
root.title("Login Page")
root.geometry("350x250")
root.resizable(False, False)
tk.Label(root, text="LOGIN PAGE", font=("Arial", 18, "bold")).pack(pady=15)
form = tk.Frame(root)
form.pack(pady=5)
tk.Label(form, text="Username:").grid(row=0, column=0, padx=8, pady=8)
user_entry = tk.Entry(form, width=22)
user_entry.grid(row=0, column=1, padx=8, pady=8)
tk.Label(form, text="Password:").grid(row=1, column=0, padx=8, pady=8)
pass_entry = tk.Entry(form, width=22, show="*")
pass_entry.grid(row=1, column=1, padx=8, pady=8)
tk.Button(root, text="Login", width=10, command=login).pack(pady=5)
tk.Button(root, text="Clear", width=10, command=clear).pack()
root.mainloop()


# ii) To design a Student Information Form

# Code-

import tkinter as tk
from tkinter import messagebox
def submit():
   name = name_entry.get()
   roll = roll_entry.get()
   course = course_entry.get()
   phone = phone_entry.get()
   gender = gender_var.get()
   if name == "" or roll == "" or course == "" or phone == "" or gender == "Select":
       messagebox.showwarning("Warning", "Please fill all fields")
   else:
       details = f"Name: {name}\nRoll No: {roll}\nCourse: {course}\nGender: {gender}\nPhone: {phone}"
       messagebox.showinfo("Student Details", details)
def clear():
   name_entry.delete(0, tk.END)
   roll_entry.delete(0, tk.END)
   course_entry.delete(0, tk.END)
   phone_entry.delete(0, tk.END)
   gender_var.set("Select")
root = tk.Tk()
root.title("Student Information Form")
root.geometry("450x420")
tk.Label(root, text="STUDENT INFORMATION FORM", font=("Arial", 16, "bold")).pack(pady=15)
form = tk.Frame(root)
form.pack(pady=5)
tk.Label(form, text="Name:").grid(row=0, column=0, padx=10, pady=7, sticky="w")
name_entry = tk.Entry(form, width=28); name_entry.grid(row=0, column=1, padx=10, pady=7)
tk.Label(form, text="Roll No:").grid(row=1, column=0, padx=10, pady=7, sticky="w")
roll_entry = tk.Entry(form, width=28); roll_entry.grid(row=1, column=1, padx=10, pady=7)
tk.Label(form, text="Course:").grid(row=2, column=0, padx=10, pady=7, sticky="w")
course_entry = tk.Entry(form, width=28); course_entry.grid(row=2, column=1, padx=10, pady=7)
tk.Label(form, text="Phone:").grid(row=3, column=0, padx=10, pady=7, sticky="w")
phone_entry = tk.Entry(form, width=28); phone_entry.grid(row=3, column=1, padx=10, pady=7)
tk.Label(form, text="Gender:").grid(row=4, column=0, padx=10, pady=7, sticky="w")
gender_var = tk.StringVar(value="Select")
tk.OptionMenu(form, gender_var, "Male", "Female", "Other").grid(row=4, column=1, padx=10, pady=7, sticky="w")
buttons = tk.Frame(root)
buttons.pack(pady=15)
tk.Button(buttons, text="Submit", width=12, command=submit).grid(row=0, column=0, padx=8)
tk.Button(buttons, text="Clear", width=12, command=clear).grid(row=0, column=1, padx=8)
root.mainloop()




10 ###############

# i) To design a program for starting a thread in Python

# Code-

import threading

def print_numbers(name):
    for i in range(1, 4):
        print(name, "-", i)

t1 = threading.Thread(target=print_numbers, args=("Thread-1",))
t2 = threading.Thread(target=print_numbers, args=("Thread-2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Main thread completed")


# ii) To illustrate the concept of Synchronization in Python

# Code

import threading

counter = 0
lock = threading.Lock()

def increase():
    global counter
    for i in range(10000):
        with lock:
            counter += 1

t1 = threading.Thread(target=increase)
t2 = threading.Thread(target=increase)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final counter value:", counter)


# iii)  To create a multithreaded Priority Queue in Python

# Code

import threading
from queue import PriorityQueue

pq = PriorityQueue()

def add_tasks(tasks):
    for item in tasks:
        pq.put(item)

def process_tasks():
    while not pq.empty():
        priority, task = pq.get()
        print("Priority:", priority, "Task:", task)
        pq.task_done()

t1 = threading.Thread(
    target=add_tasks,
    args=([(2, "Write report"), (4, "Check email")],)
)

t2 = threading.Thread(
    target=add_tasks,
    args=([(1, "Submit assignment"), (3, "Attend meeting")],)
)

t1.start()
t2.start()

t1.join()
t2.join()

t3 = threading.Thread(target=process_tasks)

t3.start()
t3.join()



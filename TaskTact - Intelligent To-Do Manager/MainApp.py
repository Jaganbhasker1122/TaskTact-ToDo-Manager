from customtkinter import *
from tkinter import *
from PIL import Image
from tkinter import ttk
import json
import os

# JSON file to store tasks
TASK_FILE = "tasks.json"

# Load tasks from JSON file safely
tasks = {}
if os.path.exists(TASK_FILE):
    try:
        with open(TASK_FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, dict):
                tasks = {k: v for k, v in data.items() if isinstance(v, dict)}
    except json.JSONDecodeError:
        tasks = {}
else:
    tasks = {}

# ---- Functions ----
def save_tasks_to_file():
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def refresh_treeview():
    tasklist.delete(*tasklist.get_children())
    for name, data in tasks.items():
        tasklist.insert("", "end", values=(name, data.get("Description",""), data.get("Priority","")))

def show_info(message):
    info_popup = CTkToplevel(app)
    info_popup.geometry("300x100")
    info_popup.title("Info")
    info_popup.resizable(False, False)
    info_popup.grab_set()
    CTkLabel(info_popup, text=message, font=("Sans-serif", 12)).pack(expand=True, pady=20)
    CTkButton(info_popup, text="OK", command=info_popup.destroy).pack(pady=(0,10))

# Add Task Popup
def addtaskfun():
    popup = CTkToplevel(app)
    popup.title("Add Task")
    popup.geometry("400x400")
    popup.resizable(False, False)
    popup.grab_set() 

    CTkLabel(popup, text="Task Name:").pack(pady=(20, 5))
    taskNameEntry = CTkEntry(popup, width=300, placeholder_text="Enter Task Name")
    taskNameEntry.pack()

    CTkLabel(popup, text="Task Description:").pack(pady=(10, 5))
    taskDescriptionEntry = CTkEntry(popup, width=300, placeholder_text="Enter Task Description")
    taskDescriptionEntry.pack()

    CTkLabel(popup, text="Priority:").pack(pady=(10, 5))
    taskPriorityEntry = CTkEntry(popup, width=300, placeholder_text="Enter Task Priority")
    taskPriorityEntry.pack()

    def saveTask():
        name = taskNameEntry.get().strip()
        desc = taskDescriptionEntry.get().strip()
        prio = taskPriorityEntry.get().strip()

        if not name:
            show_info("⚠ Task name cannot be empty!")
            return

        tasks[name] = {"Description": desc, "Priority": prio}
        save_tasks_to_file()
        refresh_treeview()
        show_info(f"Task '{name}' added successfully!")
        popup.destroy()

    CTkButton(popup, text="Add Task", command=saveTask).pack(pady=(10, 5))

# Delete selected task
def delete_task():
    selected = tasklist.selection()
    if not selected:
        show_info("⚠ Please select a task to delete!")
        return
    for item in selected:
        task_name = tasklist.item(item)["values"][0]
        if task_name in tasks:
            del tasks[task_name]
    save_tasks_to_file()
    refresh_treeview()
    show_info("Selected task(s) deleted successfully!")

# Update selected task
def update_task():
    selected = tasklist.selection()
    if not selected:
        show_info("⚠ Please select a task to update!")
        return
    item = selected[0]
    task_name = tasklist.item(item)["values"][0]
    if task_name not in tasks:
        return

    popup = CTkToplevel(app)
    popup.title("Update Task")
    popup.geometry("400x400")
    popup.resizable(False, False)
    popup.grab_set()

    CTkLabel(popup, text="Task Name:").pack(pady=(20,5))
    taskNameEntry = CTkEntry(popup, width=300)
    taskNameEntry.insert(0, task_name)
    taskNameEntry.pack()

    CTkLabel(popup, text="Task Description:").pack(pady=(10,5))
    taskDescriptionEntry = CTkEntry(popup, width=300)
    taskDescriptionEntry.insert(0, tasks[task_name]["Description"])
    taskDescriptionEntry.pack()

    CTkLabel(popup, text="Priority:").pack(pady=(10,5))
    taskPriorityEntry = CTkEntry(popup, width=300)
    taskPriorityEntry.insert(0, tasks[task_name]["Priority"])
    taskPriorityEntry.pack()

    def saveUpdate():
        new_name = taskNameEntry.get().strip()
        desc = taskDescriptionEntry.get().strip()
        prio = taskPriorityEntry.get().strip()

        if not new_name:
            show_info("⚠ Task name cannot be empty!")
            return

        if new_name != task_name and new_name in tasks:
            show_info("⚠ Task with this name already exists!")
            return

        if new_name != task_name:
            del tasks[task_name]

        tasks[new_name] = {"Description": desc, "Priority": prio}
        save_tasks_to_file()
        refresh_treeview()
        show_info(f"Task '{new_name}' updated successfully!")
        popup.destroy()

    CTkButton(popup, text="Update Task", command=saveUpdate).pack(pady=(10,5))

# ---- Main Window ----
app = CTk()
app._set_appearance_mode("dark")
app.geometry("700x600")
app.resizable(False, False)
app.title("TaskTact-Intelligent To-Do List Manager")

title = CTkLabel(
    app,
    text="TaskTact-Intelligent To-Do List Manager",
    fg_color="transparent",
    font=("Sans-serif", 16)
)
title.pack(pady=10)

button_frame = CTkFrame(app, fg_color="transparent")
button_frame.pack(pady=20)

# Load images
addbtnimg = CTkImage(Image.open("images/addIcon.png"), size=(20, 20))
updatebtnimg = CTkImage(Image.open("images/updateIcon.png"), size=(20, 20))
deletebtnimg = CTkImage(Image.open("images/deleteIcon.png"), size=(20, 20))

addbtn = CTkButton(
    master=button_frame, text="Add Task", text_color="black", fg_color="white",
    border_color="#befcef", corner_radius=15, hover_color="#befcef",
    height=50, width=70, cursor="hand2", image=addbtnimg, compound="top", command=addtaskfun
)
addbtn.grid(row=0, column=0, padx=10, pady=10)

updatebtn = CTkButton(
    master=button_frame, text="Update Task", text_color="black", fg_color="white",
    border_color="#befcef", corner_radius=15, hover_color="#befcef",
    height=50, width=70, cursor="hand2", image=updatebtnimg, compound="top", command=update_task
)
updatebtn.grid(row=0, column=1, padx=10)

deletebtn = CTkButton(
    master=button_frame, text="Delete Task", text_color="black", fg_color="white",
    border_color="#befcef", corner_radius=15, hover_color="#befcef",
    height=50, width=70, cursor="hand2", image=deletebtnimg, compound="top", command=delete_task
)
deletebtn.grid(row=0, column=2, padx=10)

# Treeview
list_frame = ttk.Frame(app)
list_frame.pack(fill="x", padx=20, pady=20)

columns = ("Task", "Task Description", "Priority")
tasklist = ttk.Treeview(master=list_frame, columns=columns, show="headings", height=50)

for col in columns:
    tasklist.heading(col, text=col)

def resize_columns(event=None):
    total_width = list_frame.winfo_width()
    if total_width <= 0:
        return
    tasklist.column("Task", width=int(total_width*0.25), anchor="center", stretch=False)
    tasklist.column("Task Description", width=int(total_width*0.55), anchor="center", stretch=False)
    tasklist.column("Priority", width=int(total_width*0.20), anchor="center", stretch=False)

list_frame.bind("<Configure>", resize_columns)
tasklist.pack(fill="x")
resize_columns()

# Load existing tasks into Treeview
refresh_treeview()

app.mainloop()

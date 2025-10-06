import customtkinter as ctk
from tkinter import ttk
from PIL import Image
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
    info_popup = ctk.CTkToplevel(app)
    info_popup.geometry("350x150")
    info_popup.title("Info")
    info_popup.resizable(False, False)
    info_popup.configure(fg_color="#1e1e2e")
    info_popup.grab_set()
    ctk.CTkLabel(
        info_popup,
        text=message,
        font=("Inter", 14),
        text_color="#ffffff",
        wraplength=300
    ).pack(expand=True, pady=20)
    ctk.CTkButton(
        info_popup,
        text="OK",
        command=info_popup.destroy,
        fg_color="#6366f1",
        hover_color="#818cf8",
        font=("Inter", 12, "bold"),
        corner_radius=10
    ).pack(pady=(0, 20))

# Add Task Popup
def addtaskfun():
    popup = ctk.CTkToplevel(app)
    popup.title("Add Task")
    popup.geometry("450x500")
    popup.resizable(False, False)
    popup.configure(fg_color="#1e1e2e")
    popup.grab_set()

    ctk.CTkLabel(
        popup,
        text="Add New Task",
        font=("Inter", 18, "bold"),
        text_color="#ffffff"
    ).pack(pady=(30, 20))

    ctk.CTkLabel(popup, text="Task Name:", font=("Inter", 14), text_color="#d1d5db").pack(pady=(10, 5))
    taskNameEntry = ctk.CTkEntry(
        popup,
        width=350,
        placeholder_text="Enter Task Name",
        font=("Inter", 12),
        corner_radius=8,
        fg_color="#2d2d3a",
        text_color="#ffffff",
        border_color="#4b5563"
    )
    taskNameEntry.pack()

    ctk.CTkLabel(popup, text="Task Description:", font=("Inter", 14), text_color="#d1d5db").pack(pady=(20, 5))
    taskDescriptionEntry = ctk.CTkEntry(
        popup,
        width=350,
        placeholder_text="Enter Task Description",
        font=("Inter", 12),
        corner_radius=8,
        fg_color="#2d2d3a",
        text_color="#ffffff",
        border_color="#4b5563"
    )
    taskDescriptionEntry.pack()

    ctk.CTkLabel(popup, text="Priority:", font=("Inter", 14), text_color="#d1d5db").pack(pady=(20, 5))
    taskPriorityEntry = ctk.CTkEntry(
        popup,
        width=350,
        placeholder_text="Enter Task Priority",
        font=("Inter", 12),
        corner_radius=8,
        fg_color="#2d2d3a",
        text_color="#ffffff",
        border_color="#4b5563"
    )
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

    ctk.CTkButton(
        popup,
        text="Add Task",
        command=saveTask,
        fg_color="#6366f1",
        hover_color="#818cf8",
        font=("Inter", 12, "bold"),
        corner_radius=10,
        height=40
    ).pack(pady=(30, 10))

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

    popup = ctk.CTkToplevel(app)
    popup.title("Update Task")
    popup.geometry("450x500")
    popup.resizable(False, False)
    popup.configure(fg_color="#1e1e2e")
    popup.grab_set()

    ctk.CTkLabel(
        popup,
        text="Update Task",
        font=("Inter", 18, "bold"),
        text_color="#ffffff"
    ).pack(pady=(30, 20))

    ctk.CTkLabel(popup, text="Task Name:", font=("Inter", 14), text_color="#d1d5db").pack(pady=(10, 5))
    taskNameEntry = ctk.CTkEntry(
        popup,
        width=350,
        font=("Inter", 12),
        corner_radius=8,
        fg_color="#2d2d3a",
        text_color="#ffffff",
        border_color="#4b5563"
    )
    taskNameEntry.insert(0, task_name)
    taskNameEntry.pack()

    ctk.CTkLabel(popup, text="Task Description:", font=("Inter", 14), text_color="#d1d5db").pack(pady=(20, 5))
    taskDescriptionEntry = ctk.CTkEntry(
        popup,
        width=350,
        font=("Inter", 12),
        corner_radius=8,
        fg_color="#2d2d3a",
        text_color="#ffffff",
        border_color="#4b5563"
    )
    taskDescriptionEntry.insert(0, tasks[task_name]["Description"])
    taskDescriptionEntry.pack()

    ctk.CTkLabel(popup, text="Priority:", font=("Inter", 14), text_color="#d1d5db").pack(pady=(20, 5))
    taskPriorityEntry = ctk.CTkEntry(
        popup,
        width=350,
        font=("Inter", 12),
        corner_radius=8,
        fg_color="#2d2d3a",
        text_color="#ffffff",
        border_color="#4b5563"
    )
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

    ctk.CTkButton(
        popup,
        text="Update Task",
        command=saveUpdate,
        fg_color="#6366f1",
        hover_color="#818cf8",
        font=("Inter", 12, "bold"),
        corner_radius=10,
        height=40
    ).pack(pady=(30, 10))

# ---- Main Window ----
app = ctk.CTk()
app._set_appearance_mode("dark")
app.geometry("800x650")
app.resizable(False, False)
app.title("TaskTact - Intelligent To-Do List Manager")

# Gradient background frame
main_frame = ctk.CTkFrame(app, fg_color=("#1e1e2e", "#181825"), corner_radius=0)
main_frame.pack(fill="both", expand=True)

# Title
title = ctk.CTkLabel(
    main_frame,
    text="TaskTact - Intelligent To-Do List Manager",
    fg_color="transparent",
    font=("Inter", 20, "bold"),
    text_color="#ffffff"
)
title.pack(pady=20)

# Button frame
button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
button_frame.pack(pady=20)

# Load images (assuming icons are available)
addbtnimg = ctk.CTkImage(Image.open("images/addIcon.png"), size=(24, 24))
updatebtnimg = ctk.CTkImage(Image.open("images/updateIcon.png"), size=(24, 24))
deletebtnimg = ctk.CTkImage(Image.open("images/deleteIcon.png"), size=(24, 24))

# Buttons with modern styling
addbtn = ctk.CTkButton(
    master=button_frame,
    text="Add Task",
    text_color="#ffffff",
    fg_color="#6366f1",
    hover_color="#818cf8",
    border_color="#4b5563",
    border_width=2,
    corner_radius=12,
    height=50,
    width=120,
    cursor="hand2",
    image=addbtnimg,
    compound="left",
    font=("Inter", 12, "bold"),
    command=addtaskfun
)
addbtn.grid(row=0, column=0, padx=15, pady=10)

updatebtn = ctk.CTkButton(
    master=button_frame,
    text="Update Task",
    text_color="#ffffff",
    fg_color="#6366f1",
    hover_color="#818cf8",
    border_color="#4b5563",
    border_width=2,
    corner_radius=12,
    height=50,
    width=120,
    cursor="hand2",
    image=updatebtnimg,
    compound="left",
    font=("Inter", 12, "bold"),
    command=update_task
)
updatebtn.grid(row=0, column=1, padx=15, pady=10)

deletebtn = ctk.CTkButton(
    master=button_frame,
    text="Delete Task",
    text_color="#ffffff",
    fg_color="#ef4444",
    hover_color="#f87171",
    border_color="#4b5563",
    border_width=2,
    corner_radius=12,
    height=50,
    width=120,
    cursor="hand2",
    image=deletebtnimg,
    compound="left",
    font=("Inter", 12, "bold"),
    command=delete_task
)
deletebtn.grid(row=0, column=2, padx=15, pady=10)

# Treeview with custom style
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background="#2d2d3a",
    foreground="#ffffff",
    fieldbackground="#2d2d3a",
    borderwidth=0,
    rowheight=30
)
style.configure(
    "Treeview.Heading",
    background="#6366f1",
    foreground="#ffffff",
    font=("Inter", 12, "bold"),
    borderwidth=0
)
style.map(
    "Treeview",
    background=[("selected", "#4b5563")]
)

list_frame = ttk.Frame(main_frame)
list_frame.pack(fill="x", padx=30, pady=20)

columns = ("Task", "Task Description", "Priority")
tasklist = ttk.Treeview(master=list_frame, columns=columns, show="headings", height=15)

for col in columns:
    tasklist.heading(col, text=col, anchor="center")
    tasklist.column(col, anchor="center")

def resize_columns(event=None):
    total_width = list_frame.winfo_width()
    if total_width <= 0:
        return
    tasklist.column("Task", width=int(total_width*0.25), anchor="center")
    tasklist.column("Task Description", width=int(total_width*0.50), anchor="center")
    tasklist.column("Priority", width=int(total_width*0.20), anchor="center")

list_frame.bind("<Configure>", resize_columns)
tasklist.pack(fill="x", padx=10, pady=10)

# Load existing tasks into Treeview
refresh_treeview()

app.mainloop()

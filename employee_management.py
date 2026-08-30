import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Employee Management System")
root.geometry("900x600")

# Title
title = tk.Label(
    root,
    text="EMPLOYEE MANAGEMENT SYSTEM",
    font=("Times New Roman", 22, "bold")
)
title.pack(pady=20)

# Input Frame
frame = tk.Frame(root)
frame.pack(pady=10)

# Employee ID
tk.Label(frame, text="Employee ID", font=("Times New Roman", 12)).grid(row=0, column=0, padx=10, pady=8)
employee_id = tk.Entry(frame, width=30)
employee_id.grid(row=0, column=1, padx=10, pady=8)

# Name
tk.Label(frame, text="Name", font=("Times New Roman", 12)).grid(row=1, column=0, padx=10, pady=8)
name = tk.Entry(frame, width=30)
name.grid(row=1, column=1, padx=10, pady=8)

# Department
tk.Label(frame, text="Department", font=("Times New Roman", 12)).grid(row=2, column=0, padx=10, pady=8)
department = tk.Entry(frame, width=30)
department.grid(row=2, column=1, padx=10, pady=8)

# Job Title
tk.Label(frame, text="Job Title", font=("Times New Roman", 12)).grid(row=3, column=0, padx=10, pady=8)
job_title = tk.Entry(frame, width=30)
job_title.grid(row=3, column=1, padx=10, pady=8)

# Salary
tk.Label(frame, text="Salary", font=("Times New Roman", 12)).grid(row=4, column=0, padx=10, pady=8)
salary = tk.Entry(frame, width=30)
salary.grid(row=4, column=1, padx=10, pady=8)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

tk.Button(
    button_frame,
    text="ADD EMPLOYEE",
    width=18
).grid(row=0, column=0, padx=8)

tk.Button(
    button_frame,
    text="VIEW EMPLOYEES",
    width=18
).grid(row=0, column=1, padx=8)

tk.Button(
    button_frame,
    text="SEARCH",
    width=18
).grid(row=0, column=2, padx=8)

tk.Button(
    button_frame,
    text="UPDATE",
    width=18
).grid(row=1, column=0, padx=8, pady=10)

tk.Button(
    button_frame,
    text="DELETE",
    width=18
).grid(row=1, column=1, padx=8, pady=10)

tk.Button(
    button_frame,
    text="DATA ANALYSIS",
    width=18
).grid(row=1, column=2, padx=8, pady=10)

# Exit
tk.Button(
    root,
    text="EXIT",
    width=18,
    command=root.destroy
).pack(pady=15)

root.mainloop()
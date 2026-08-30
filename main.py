import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import os
import subprocess
import sys

# =========================================================
# FILE PATH
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "sample kagle data.csv")
ANALYSIS_FILE = os.path.join(BASE_DIR, "data_analysis.py")


# =========================================================
# DATA COLUMNS
# =========================================================

COLUMNS = [
    "Employee_ID",
    "Name",
    "Age",
    "Gender",
    "City",
    "Education",
    "Department",
    "Job_Title",
    "Join_Date",
    "Years_at_Company",
    "Salary_INR",
    "Performance_Rating",
    "Leaves_Taken",
    "Employment_Status"
]


# =========================================================
# LOAD DATA
# =========================================================

if os.path.exists(CSV_FILE):
    try:
        df = pd.read_csv(CSV_FILE)
    except Exception:
        df = pd.DataFrame(columns=COLUMNS)
else:
    df = pd.DataFrame(columns=COLUMNS)


# =========================================================
# GLOBAL VARIABLES
# =========================================================

login_window = None
root = None
entries = {}

total_employee_label = None
department_label = None
salary_label = None
status_label = None


# =========================================================
# SAVE DATA
# =========================================================

def save_data():
    try:
        df.to_csv(CSV_FILE, index=False)
        return True
    except Exception as e:
        messagebox.showerror(
            "Save Error",
            f"Error while saving data:\n{e}"
        )
        return False


# =========================================================
# CLEAR FIELDS
# =========================================================

def clear_fields():
    for entry in entries.values():
        entry.delete(0, tk.END)

    if entries:
        entries["Employee_ID"].focus()


# =========================================================
# UPDATE DASHBOARD
# =========================================================

def update_dashboard():

    global total_employee_label
    global department_label
    global salary_label

    if total_employee_label is None:
        return

    total_employees = len(df)

    if "Department" in df.columns:
        departments = df["Department"].dropna().nunique()
    else:
        departments = 0

    if "Salary_INR" in df.columns and len(df) > 0:

        salary = pd.to_numeric(
            df["Salary_INR"],
            errors="coerce"
        )

        average_salary = salary.mean()

        if pd.isna(average_salary):
            average_salary = 0
    else:
        average_salary = 0

    total_employee_label.config(
        text=str(total_employees)
    )

    department_label.config(
        text=str(departments)
    )

    salary_label.config(
        text=f"₹{average_salary:,.0f}"
    )


# =========================================================
# STATUS MESSAGE
# =========================================================

def update_status(message):
    global status_label

    if status_label:
        status_label.config(
            text=f"  {message}"
        )


# =========================================================
# VALIDATE EMPLOYEE DATA
# =========================================================

def validate_employee():

    employee_id = entries["Employee_ID"].get().strip()
    name = entries["Name"].get().strip()
    age = entries["Age"].get().strip()
    salary = entries["Salary_INR"].get().strip()
    years = entries["Years_at_Company"].get().strip()
    performance = entries["Performance_Rating"].get().strip()
    leaves = entries["Leaves_Taken"].get().strip()

    if employee_id == "":
        messagebox.showwarning(
            "Required Field",
            "Employee ID is required."
        )
        return False

    if name == "":
        messagebox.showwarning(
            "Required Field",
            "Name is required."
        )
        return False

    if age:
        try:
            if int(float(age)) < 18 or int(float(age)) > 70:
                messagebox.showwarning(
                    "Invalid Age",
                    "Age must be between 18 and 70."
                )
                return False
        except ValueError:
            messagebox.showwarning(
                "Invalid Age",
                "Please enter a valid number for Age."
            )
            return False

    if salary:
        try:
            if float(salary) < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Invalid Salary",
                "Please enter a valid number for Salary."
            )
            return False

    if years:
        try:
            if float(years) < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Invalid Years",
                "Please enter a valid number for Years at Company."
            )
            return False

    if performance:
        try:
            rating = float(performance)

            if rating < 0 or rating > 5:
                messagebox.showwarning(
                    "Invalid Rating",
                    "Performance Rating must be between 0 and 5."
                )
                return False

        except ValueError:
            messagebox.showwarning(
                "Invalid Rating",
                "Please enter a valid number for Performance Rating."
            )
            return False

    if leaves:
        try:
            if int(float(leaves)) < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Invalid Leaves",
                "Please enter a valid number for Leaves."
            )
            return False

    return True


# =========================================================
# ADD EMPLOYEE
# =========================================================

def add_employee():

    global df

    if not validate_employee():
        return

    employee_id = entries["Employee_ID"].get().strip()

    if employee_id in df["Employee_ID"].astype(str).values:

        messagebox.showerror(
            "Duplicate ID",
            "This Employee ID already exists."
        )

        return

    new_employee = {}

    for column in COLUMNS:
        new_employee[column] = entries[column].get().strip()

    df = pd.concat(
        [
            df,
            pd.DataFrame([new_employee])
        ],
        ignore_index=True
    )

    if save_data():

        update_dashboard()

        update_status(
            f"Employee {employee_id} successfully added."
        )

        messagebox.showinfo(
            "Success",
            "Employee successfully added!"
        )

        clear_fields()


# =========================================================
# VIEW EMPLOYEES
# =========================================================

def view_employees():

    window = tk.Toplevel(root)

    window.title(
        "Employee Records"
    )

    window.geometry(
        "1250x650"
    )

    window.configure(
        bg="#f4f6f8"
    )

    # TITLE

    title = tk.Label(
        window,
        text="EMPLOYEE RECORDS",
        font=("Segoe UI", 18, "bold"),
        bg="#f4f6f8"
    )

    title.pack(
        pady=15
    )

    # TABLE FRAME

    table_frame = tk.Frame(
        window,
        bg="#f4f6f8"
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    columns = list(df.columns)

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:

        tree.heading(
            column,
            text=column
        )

        tree.column(
            column,
            width=130,
            anchor="center"
        )

    # INSERT DATA

    for _, row in df.iterrows():

        tree.insert(
            "",
            tk.END,
            values=list(row)
        )

    # SCROLLBARS

    vertical_scroll = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    horizontal_scroll = ttk.Scrollbar(
        table_frame,
        orient="horizontal",
        command=tree.xview
    )

    tree.configure(
        yscrollcommand=vertical_scroll.set,
        xscrollcommand=horizontal_scroll.set
    )

    tree.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    vertical_scroll.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    horizontal_scroll.grid(
        row=1,
        column=0,
        sticky="ew"
    )

    table_frame.rowconfigure(
        0,
        weight=1
    )

    table_frame.columnconfigure(
        0,
        weight=1
    )


# =========================================================
# SEARCH EMPLOYEE
# =========================================================

def search_employee():

    employee_id = entries["Employee_ID"].get().strip()

    if employee_id == "":
        messagebox.showwarning(
            "Search",
            "Please enter Employee ID."
        )
        return

    result = df[
        df["Employee_ID"].astype(str) == employee_id
    ]

    if result.empty:

        messagebox.showerror(
            "Not Found",
            "Employee not found."
        )

        update_status(
            "Employee not found."
        )

        return

    employee = result.iloc[0]

    # Fill fields automatically

    for column in COLUMNS:

        entries[column].delete(
            0,
            tk.END
        )

        entries[column].insert(
            0,
            str(employee[column])
        )

    details = ""

    for column in COLUMNS:
        details += (
            f"{column}: {employee[column]}\n"
        )

    messagebox.showinfo(
        "Employee Details",
        details
    )

    update_status(
        f"Employee {employee_id} found."
    )


# =========================================================
# UPDATE EMPLOYEE
# =========================================================

def update_employee():

    global df

    employee_id = entries["Employee_ID"].get().strip()

    if employee_id == "":
        messagebox.showwarning(
            "Update",
            "Please enter Employee ID."
        )
        return

    if not validate_employee():
        return

    index_list = df.index[
        df["Employee_ID"].astype(str) == employee_id
    ].tolist()

    if not index_list:

        messagebox.showerror(
            "Not Found",
            "Employee not found."
        )

        return

    index = index_list[0]

    for column in COLUMNS:

        if column != "Employee_ID":

            df.loc[
                index,
                column
            ] = entries[column].get().strip()

    if save_data():

        update_dashboard()

        update_status(
            f"Employee {employee_id} updated."
        )

        messagebox.showinfo(
            "Success",
            "Employee updated successfully!"
        )


# =========================================================
# DELETE EMPLOYEE
# =========================================================

def delete_employee():

    global df

    employee_id = entries["Employee_ID"].get().strip()

    if employee_id == "":
        messagebox.showwarning(
            "Delete",
            "Please enter Employee ID."
        )
        return

    result = df[
        df["Employee_ID"].astype(str) == employee_id
    ]

    if result.empty:

        messagebox.showerror(
            "Not Found",
            "Employee not found."
        )

        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Do you want to delete Employee {employee_id}?"
    )

    if confirm:

        df = df[
            df["Employee_ID"].astype(str) != employee_id
        ].reset_index(drop=True)

        if save_data():

            update_dashboard()

            update_status(
                f"Employee {employee_id} deleted."
            )

            messagebox.showinfo(
                "Deleted",
                "Employee deleted successfully!"
            )

            clear_fields()


# =========================================================
# DATA ANALYSIS
# =========================================================

def open_data_analysis():

    if not os.path.exists(ANALYSIS_FILE):

        messagebox.showerror(
            "File Not Found",
            "data_analysis.py file was not found."
        )

        return

    try:

        subprocess.Popen(
            [
                sys.executable,
                ANALYSIS_FILE
            ],
            cwd=BASE_DIR
        )

        update_status(
            "Data Analysis opened."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Data Analysis failed to open:\n{e}"
        )


# =========================================================
# LOGOUT
# =========================================================

def logout():

    confirm = messagebox.askyesno(
        "Logout",
        "Do you want to logout?"
    )

    if confirm:

        root.destroy()

        login_window.deiconify()


# =========================================================
# EXIT APPLICATION
# =========================================================

def exit_application():

    confirm = messagebox.askyesno(
        "Exit",
        "Do you want to close the application?"
    )

    if confirm:

        login_window.destroy()


# =========================================================
# DASHBOARD CARD
# =========================================================

def create_card(parent, title, row, column):

    card = tk.Frame(
        parent,
        bg="white",
        bd=1,
        relief="solid",
        width=240,
        height=100
    )

    card.grid(
        row=row,
        column=column,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    card.grid_propagate(False)

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 11, "bold"),
        bg="white"
    ).pack(
        pady=(15, 3)
    )

    value = tk.Label(
        card,
        text="0",
        font=("Segoe UI", 22, "bold"),
        bg="white"
    )

    value.pack()

    return value


# =========================================================
# MAIN WINDOW
# =========================================================

def open_main_window():

    global root
    global entries
    global total_employee_label
    global department_label
    global salary_label
    global status_label

    root = tk.Toplevel(login_window)

    root.title(
        "Employee Management System"
    )

    root.geometry(
        "1200x850"
    )

    root.minsize(
        1000,
        750
    )

    root.configure(
        bg="#eef1f5"
    )

    # =====================================================
    # HEADER
    # =====================================================

    header = tk.Frame(
        root,
        bg="#1f2937",
        height=80
    )

    header.pack(
        fill="x"
    )

    tk.Label(
        header,
        text="EMPLOYEE MANAGEMENT SYSTEM",
        font=("Segoe UI", 22, "bold"),
        bg="#1f2937",
        fg="white"
    ).pack(
        side="left",
        padx=30,
        pady=20
    )

    tk.Button(
        header,
        text="LOGOUT",
        command=logout,
        font=("Segoe UI", 10, "bold"),
        bg="#dc2626",
        fg="white",
        activebackground="#b91c1c",
        activeforeground="white",
        relief="flat",
        padx=18,
        pady=7,
        cursor="hand2"
    ).pack(
        side="right",
        padx=25
    )

    # =====================================================
    # DASHBOARD
    # =====================================================

    dashboard = tk.Frame(
        root,
        bg="#eef1f5"
    )

    dashboard.pack(
        fill="x",
        padx=25,
        pady=15
    )

    tk.Label(
        dashboard,
        text="Dashboard",
        font=("Segoe UI", 17, "bold"),
        bg="#eef1f5"
    ).grid(
        row=0,
        column=0,
        columnspan=3,
        sticky="w",
        pady=(0, 5)
    )

    total_employee_label = create_card(
        dashboard,
        "TOTAL EMPLOYEES",
        1,
        0
    )

    department_label = create_card(
        dashboard,
        "DEPARTMENTS",
        1,
        1
    )

    salary_label = create_card(
        dashboard,
        "AVERAGE SALARY",
        1,
        2
    )

    dashboard.columnconfigure(
        0,
        weight=1
    )

    dashboard.columnconfigure(
        1,
        weight=1
    )

    dashboard.columnconfigure(
        2,
        weight=1
    )

    # =====================================================
    # FORM AREA
    # =====================================================

    form_container = tk.Frame(
        root,
        bg="white",
        bd=1,
        relief="solid"
    )

    form_container.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=5
    )

    tk.Label(
        form_container,
        text="Employee Information",
        font=("Segoe UI", 16, "bold"),
        bg="white"
    ).pack(
        anchor="w",
        padx=20,
        pady=(15, 5)
    )

    input_frame = tk.Frame(
        form_container,
        bg="white"
    )

    input_frame.pack(
        padx=20,
        pady=5
    )

    # =====================================================
    # FIELDS
    # =====================================================

    entries = {}

    for i, field in enumerate(COLUMNS):

        row = i // 2
        column = (i % 2) * 2

        tk.Label(
            input_frame,
            text=field.replace("_", " "),
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).grid(
            row=row,
            column=column,
            padx=8,
            pady=5,
            sticky="e"
        )

        entry = tk.Entry(
            input_frame,
            width=30,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1
        )

        entry.grid(
            row=row,
            column=column + 1,
            padx=8,
            pady=5,
            ipady=3
        )

        entries[field] = entry

    # =====================================================
    # BUTTONS
    # =====================================================

    button_frame = tk.Frame(
        form_container,
        bg="white"
    )

    button_frame.pack(
        pady=15
    )

    button_style = {
        "font": ("Segoe UI", 10, "bold"),
        "width": 17,
        "height": 2,
        "relief": "flat",
        "cursor": "hand2"
    }

    # ADD

    tk.Button(
        button_frame,
        text="ADD EMPLOYEE",
        command=add_employee,
        bg="#16a34a",
        fg="white",
        activebackground="#15803d",
        activeforeground="white",
        **button_style
    ).grid(
        row=0,
        column=0,
        padx=5,
        pady=5
    )

    # VIEW

    tk.Button(
        button_frame,
        text="VIEW EMPLOYEES",
        command=view_employees,
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        **button_style
    ).grid(
        row=0,
        column=1,
        padx=5,
        pady=5
    )

    # SEARCH

    tk.Button(
        button_frame,
        text="SEARCH",
        command=search_employee,
        bg="#7c3aed",
        fg="white",
        activebackground="#6d28d9",
        activeforeground="white",
        **button_style
    ).grid(
        row=0,
        column=2,
        padx=5,
        pady=5
    )

    # UPDATE

    tk.Button(
        button_frame,
        text="UPDATE",
        command=update_employee,
        bg="#f59e0b",
        fg="white",
        activebackground="#d97706",
        activeforeground="white",
        **button_style
    ).grid(
        row=1,
        column=0,
        padx=5,
        pady=5
    )

    # DELETE

    tk.Button(
        button_frame,
        text="DELETE",
        command=delete_employee,
        bg="#dc2626",
        fg="white",
        activebackground="#b91c1c",
        activeforeground="white",
        **button_style
    ).grid(
        row=1,
        column=1,
        padx=5,
        pady=5
    )

    # DATA ANALYSIS

    tk.Button(
        button_frame,
        text="DATA ANALYSIS",
        command=open_data_analysis,
        bg="#0891b2",
        fg="white",
        activebackground="#0e7490",
        activeforeground="white",
        **button_style
    ).grid(
        row=1,
        column=2,
        padx=5,
        pady=5
    )

    # CLEAR

    tk.Button(
        button_frame,
        text="CLEAR",
        command=clear_fields,
        bg="#64748b",
        fg="white",
        activebackground="#475569",
        activeforeground="white",
        **button_style
    ).grid(
        row=2,
        column=0,
        padx=5,
        pady=5
    )

    # EXIT

    tk.Button(
        button_frame,
        text="EXIT",
        command=exit_application,
        bg="#111827",
        fg="white",
        activebackground="#030712",
        activeforeground="white",
        **button_style
    ).grid(
        row=2,
        column=1,
        padx=5,
        pady=5
    )

    # =====================================================
    # STATUS BAR
    # =====================================================

    status_label = tk.Label(
        root,
        text="  Ready",
        font=("Segoe UI", 9),
        bg="#1f2937",
        fg="white",
        anchor="w"
    )

    status_label.pack(
        fill="x",
        side="bottom"
    )

    # =====================================================
    # DASHBOARD UPDATE
    # =====================================================

    update_dashboard()

    update_status(
        "Employee Management System ready."
    )

    login_window.withdraw()

    # =====================================================
    # WINDOW CLOSE
    # =====================================================

    root.protocol(
        "WM_DELETE_WINDOW",
        exit_application
    )


# =========================================================
# LOGIN FUNCTION
# =========================================================

def login():

    username = username_entry.get().strip()
    password = password_entry.get()

    # LOGIN CREDENTIALS

    users = {
        "vickyy": "vicky@08",
        "aditya": "aditya@77",
        "chaitrali": "chaitrali@10",
        "divya": "divya@04"
    }

    if username in users and password == users[username]:

        username_entry.delete(
            0,
            tk.END
        )

        password_entry.delete(
            0,
            tk.END
        )

        open_main_window()

    else:

        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password."
        )

        password_entry.delete(
            0,
            tk.END
        )

        password_entry.focus()
# =========================================================
# LOGIN WINDOW
# =========================================================

login_window = tk.Tk()

login_window.title(
    "Employee Management System - Login"
)

login_window.geometry(
    "520x430"
)

login_window.resizable(
    False,
    False
)

login_window.configure(
    bg="#1f2937"
)


# =========================================================
# LOGIN CARD
# =========================================================

login_card = tk.Frame(
    login_window,
    bg="white",
    bd=1,
    relief="solid"
)

login_card.place(
    relx=0.5,
    rely=0.5,
    anchor="center",
    width=420,
    height=350
)


# =========================================================
# LOGIN TITLE
# =========================================================

tk.Label(
    login_card,
    text="EMPLOYEE MANAGEMENT",
    font=("Segoe UI", 20, "bold"),
    bg="white"
).pack(
    pady=(30, 5)
)

tk.Label(
    login_card,
    text="SYSTEM",
    font=("Segoe UI", 20, "bold"),
    bg="white"
).pack(
    pady=(0, 20)
)


# =========================================================
# USERNAME
# =========================================================

tk.Label(
    login_card,
    text="Username",
    font=("Segoe UI", 10, "bold"),
    bg="white"
).pack(
    anchor="w",
    padx=55
)

username_entry = tk.Entry(
    login_card,
    width=30,
    font=("Segoe UI", 11),
    relief="solid",
    bd=1
)

username_entry.pack(
    pady=7,
    ipady=5
)


# =========================================================
# PASSWORD
# =========================================================

tk.Label(
    login_card,
    text="Password",
    font=("Segoe UI", 10, "bold"),
    bg="white"
).pack(
    anchor="w",
    padx=55,
    pady=(8, 0)
)

password_entry = tk.Entry(
    login_card,
    width=30,
    font=("Segoe UI", 11),
    show="*",
    relief="solid",
    bd=1
)

password_entry.pack(
    pady=7,
    ipady=5
)


# =========================================================
# LOGIN BUTTON
# =========================================================

tk.Button(
    login_card,
    text="LOGIN",
    command=login,
    width=25,
    font=("Segoe UI", 10, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    relief="flat",
    cursor="hand2"
).pack(
    pady=15,
    ipady=5
)


# =========================================================
# EXIT BUTTON
# =========================================================

tk.Button(
    login_card,
    text="EXIT",
    command=exit_application,
    width=25,
    font=("Segoe UI", 10, "bold"),
    bg="#dc2626",
    fg="white",
    activebackground="#b91c1c",
    activeforeground="white",
    relief="flat",
    cursor="hand2"
).pack(
    ipady=5
)


# =========================================================
# ENTER KEY LOGIN
# =========================================================

login_window.bind(
    "<Return>",
    lambda event: login()
)


# =========================================================
# START
# =========================================================

username_entry.focus()

login_window.mainloop()
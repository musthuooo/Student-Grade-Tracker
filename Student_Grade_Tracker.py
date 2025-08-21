import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import matplotlib.pyplot as plt
import datetime

FILE = "grades.csv"

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        self.date = datetime.datetime.now().strftime("%d-%m-%Y")

    def total(self):
        return sum(self.marks.values())

    def average(self):
        return self.total() / len(self.marks) if self.marks else 0

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "Fail"

    def to_dict(self):
        return {
            "Name": self.name,
            "Marks": ";".join([f"{s}:{m}" for s, m in self.marks.items()]),
            "Total": self.total(),
            "Average": round(self.average(), 2),
            "Grade": self.grade(),
            "Date": self.date
        }

def save_student(student):
    df_new = pd.DataFrame([student.to_dict()])
    try:
        df = pd.read_csv(FILE)
        df = pd.concat([df, df_new], ignore_index=True)
    except FileNotFoundError:
        df = df_new
    df.to_csv(FILE, index=False)

def view_all_students():
    try:
        df = pd.read_csv(FILE)
    except FileNotFoundError:
        messagebox.showinfo("Info", "No records found.")
        return
    
    top = tk.Toplevel(root)
    top.title("All Student Records")
    tree = ttk.Treeview(top, columns=list(df.columns), show="headings")
    tree.pack(fill=tk.BOTH, expand=True)
    
    for col in df.columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center")
    for _, row in df.iterrows():
        tree.insert("", tk.END, values=list(row))

def plot_totals():
    try:
        df = pd.read_csv(FILE)
        plt.bar(df["Name"], df["Total"], color="skyblue")
        plt.title("Total Marks by Student")
        plt.xlabel("Student")
        plt.ylabel("Total Marks")
        plt.xticks(rotation=45)
        plt.show()
    except FileNotFoundError:
        messagebox.showinfo("Info", "No records found.")

def plot_grade_distribution():
    try:
        df = pd.read_csv(FILE)
        grade_counts = df["Grade"].value_counts()
        grade_counts.plot.pie(autopct="%1.1f%%", startangle=90, colormap="Set3")
        plt.title("Grade Distribution")
        plt.ylabel("")
        plt.show()
    except FileNotFoundError:
        messagebox.showinfo("Info", "No records found.")

def add_student_gui():
    def submit():
        name = entry_name.get()
        marks_input = entry_marks.get()

        try:
            marks_dict = {}
            for part in marks_input.split(","):
                subject, score = part.split(":")
                marks_dict[subject.strip()] = int(score.strip())
        except Exception:
            messagebox.showerror("Error", "Enter marks as Subject:Score (comma separated)")
            return

        student = Student(name, marks_dict)
        save_student(student)
        messagebox.showinfo("Success", f"Record saved for {name}")
        win.destroy()

    win = tk.Toplevel(root)
    win.title("Add Student Record")

    tk.Label(win, text="Name:").pack(pady=5)
    entry_name = tk.Entry(win)
    entry_name.pack(pady=5)

    tk.Label(win, text="Marks (format: Math:90, Science:80):").pack(pady=5)
    entry_marks = tk.Entry(win, width=40)
    entry_marks.pack(pady=5)

    tk.Button(win, text="Save", command=submit).pack(pady=10)


root = tk.Tk()
root.title("Student Grade Tracker")
root.geometry("400x300")

tk.Button(root, text="Add Student Record", command=add_student_gui).pack(pady=10)
tk.Button(root, text="View All Records", command=view_all_students).pack(pady=10)
tk.Button(root, text="Plot Student Totals", command=plot_totals).pack(pady=10)
tk.Button(root, text="Plot Grade Distribution", command=plot_grade_distribution).pack(pady=10)
tk.Button(root, text="Exit", command=root.destroy).pack(pady=10)

root.mainloop()




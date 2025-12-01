import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os

# File to store BMI records
DATA_FILE = "bmi_data.csv"

# Function to calculate BMI
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Weight and height must be positive numbers!")
            return

        bmi = weight / (height ** 2)
        category = classify_bmi(bmi)

        result_label.config(text=f"BMI: {bmi:.2f}\nCategory: {category}")

        save_data(weight, height, bmi, category)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values!")

# Function to classify BMI
def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

# Save data to CSV
def save_data(weight, height, bmi, category):
    file_exists = os.path.isfile(DATA_FILE)
    with open(DATA_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Weight (kg)", "Height (m)", "BMI", "Category"])
        writer.writerow([weight, height, bmi, category])

# Load history
def load_history():
    if not os.path.isfile(DATA_FILE):
        messagebox.showinfo("No Data", "No history records found.")
        return

    history_window = tk.Toplevel(app)
    history_window.title("BMI History")
    history_window.geometry("500x300")

    tree = ttk.Treeview(history_window, columns=("W", "H", "BMI", "C"), show="headings")
    tree.heading("W", text="Weight (kg)")
    tree.heading("H", text="Height (m)")
    tree.heading("BMI", text="BMI")
    tree.heading("C", text="Category")
    tree.pack(fill=tk.BOTH, expand=True)

    with open(DATA_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            tree.insert("", tk.END, values=row)

# MAIN GUI
app = tk.Tk()
app.title("Advanced BMI Calculator")
app.geometry("400x400")

tk.Label(app, text="BMI Calculator", font=("Arial", 20, "bold")).pack(pady=10)

# Weight
tk.Label(app, text="Enter Weight (kg):").pack()
weight_entry = tk.Entry(app)
weight_entry.pack()

# Height
tk.Label(app, text="Enter Height (m):").pack()
height_entry = tk.Entry(app)
height_entry.pack()

# Calculate Button
tk.Button(app, text="Calculate BMI", command=calculate_bmi, bg="lightblue").pack(pady=10)

# Result Label
result_label = tk.Label(app, text="", font=("Arial", 14))
result_label.pack()

# History Button
tk.Button(app, text="View History", command=load_history, bg="lightgreen").pack(pady=10)

# Run App
app.mainloop()

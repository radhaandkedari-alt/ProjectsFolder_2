import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        p = float(principal_entry.get())
        t = float(time_entry.get())
        r = float(rate_entry.get())

        simple_interest = (p * r * t) / 100

        amount = p * ((1 + r / 100) ** t)
        compound_interest = amount - p

        si_result_label.config(text=f"Simple Interest: {simple_interest:.2f}")
        ci_result_label.config(text=f"Compound Interest: {compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

root = tk.Tk()
root.geometry("400x400")

root.title("Age Calculator App")
root.configure(bg="#E8F4F8") 

title_label = tk.Label(
    root, 
    text="Interest Calculator", 
    font=("Arial", 16, "bold"), 
    bg="#E8F4F8", 
    fg="#0D3B66"
)
title_label.pack(pady=15)

input_frame = tk.Frame(root, bg="#E8F4F8")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Principal Amount:", font=("Arial", 11), bg="#E8F4F8", fg="#1D3557").grid(row=0, column=0, padx=10, pady=8, sticky="e")
principal_entry = tk.Entry(input_frame, font=("Arial", 11), width=18)
principal_entry.grid(row=0, column=1, padx=10, pady=8)

tk.Label(input_frame, text="Time (in years):", font=("Arial", 11), bg="#E8F4F8", fg="#1D3557").grid(row=1, column=0, padx=10, pady=8, sticky="e")
time_entry = tk.Entry(input_frame, font=("Arial", 11), width=18)
time_entry.grid(row=1, column=1, padx=10, pady=8)

tk.Label(input_frame, text="Rate of Interest (%):", font=("Arial", 11), bg="#E8F4F8", fg="#1D3557").grid(row=2, column=0, padx=10, pady=8, sticky="e")
rate_entry = tk.Entry(input_frame, font=("Arial", 11), width=18)
rate_entry.grid(row=2, column=1, padx=10, pady=8)

calc_button = tk.Button(
    root, 
    text="Calculate Interest", 
    font=("Arial", 12, "bold"), 
    bg="#2A9D8F", 
    fg="white", 
    padx=15, 
    pady=5, 
    command=calculate_interest
)
calc_button.pack(pady=15)

si_result_label = tk.Label(root, text="Simple Interest: 0.00", font=("Arial", 12, "bold"), bg="#E8F4F8", fg="#264653")
si_result_label.pack(pady=5)

ci_result_label = tk.Label(root, text="Compound Interest: 0.00", font=("Arial", 12, "bold"), bg="#E8F4F8", fg="#264653")
ci_result_label.pack(pady=5)

root.mainloop()

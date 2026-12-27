import tkinter as tk

def check_strength():
    password = password_entry.get()
    length = len(password)
    
    if length == 0:
        result_label.config(text="Please enter a password", fg="black")
    elif length <= 5:
        result_label.config(text="Strength: Weak", fg="red")
    elif 6 <= length <= 8:
        result_label.config(text="Strength: Medium", fg="#D4AC0D") 
    elif 8 < length <= 12:
        result_label.config(text="Strength: Strong", fg="lightgreen")
    else: # length > 12
        result_label.config(text="Strength: Very Strong", fg="darkgreen")

root = tk.Tk()
root.geometry("400x400")

root.title("Length Converter App")

root.configure(bg="#F4F6F7")

title_label = tk.Label(
    root, 
    text="Password Strength Checker", 
    font=("Arial", 16, "bold"), 
    bg="#F4F6F7", 
    fg="#2C3E50"
)
title_label.pack(pady=30)

instruction_label = tk.Label(
    root, 
    text="Enter your password below:", 
    font=("Arial", 12), 
    bg="#F4F6F7"
)
instruction_label.pack(pady=5)

password_entry = tk.Entry(root, font=("Arial", 14), width=22, justify="center")
password_entry.pack(pady=10)

check_button = tk.Button(
    root, 
    text="Check Strength", 
    font=("Arial", 12, "bold"), 
    bg="#3498DB", 
    fg="white", 
    command=check_strength
)
check_button.pack(pady=20)

result_label = tk.Label(
    root, 
    text="", 
    font=("Arial", 14, "bold"), 
    bg="#F4F6F7"
)
result_label.pack(pady=20)

root.mainloop()

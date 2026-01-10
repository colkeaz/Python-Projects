import tkinter as tk
import string

# Version 1
# def check_password(event):
#     password = entry_password.get()
#     score = 0
#     feedback =[]
#
#     #Criteria 1: Length
#     if len(password) >= 8:
#         score += 1
#
#     #Criteria 2: Numbers
#     if any(char.isdigit() for char in password):
#         score += 1
#
#     #Criteria 3: Special Characters
#     special_chars = string.punctuation
#     if any(char in special_chars for char in password):
#         score += 1
#
#     #Critera 4: Uppercase Letters
#     if any(char.isupper() for char in password):
#         score += 1
#
#     #Critera 5: LowerCase Letters
#     if any(char.islower() for char in password):
#         score += 1
#
#
#     if score == 0:
#         lbl_result.configure(text="Enter Password....", fg="black")
#     elif score < 3:
#         lbl_result.configure(text=f"Password is weak ({score}/5)", fg="red")
#     elif score < 5:
#         lbl_result.configure(text=f"Password is Medium ({score}/5)", fg="orange")
#     else:
#         lbl_result.configure(text=f"Password is Strong ({score}/5)", fg="green")
#
# root = tk.Tk()
# root.title("Password Security Measurer")
# root.geometry("300x200")
#
# label_instruction = tk.Label(root, text = "Type your password: ")
# label_instruction.pack()
#
# entry_password = tk.Entry(root, show="*", width=30)
# entry_password.pack(pady =5)
#
# entry_password.bind('<KeyRelease>', check_password)
#
# lbl_result = tk.Label(root, text = "Start typing.... ", font=("Arial", 12, "bold"))
# lbl_result.pack(pady =20)
#
# root.mainloop()

#Version 2

def check_password(event):
    password = entry_password.get()

    color_pass = "green"
    color_fail = "red"
    icon_pass = "✅"
    icon_fail = "❌"

    def update_label(label, condition_met):
        if condition_met:
            # label.config(fg = color_pass, text =label.cget("text").replace(icon_pass, icon_fail))
            new_text = label.cget("text").replace(icon_fail, icon_pass)
            label.config(fg=color_pass, text=new_text)
        else:
            text = label.cget("text").replace(icon_pass, icon_fail)
            label.config(fg=color_fail, text=text)

    #Criteria 1: Length
    update_label(lbl_length, len(password) >= 8)
    #Criteria 2: Number
    update_label(lbl_number, any(char.isdigit() for char in password))
    #Criteria 3: Special Character
    update_label(lbl_special, any(char in string.punctuation for char in password))
    #Criteria 4: Uppercase Letters
    update_label(lbl_upper, any(char.isupper() for char in password))
    #Criteria 5: Lowercase Letters
    update_label(lbl_lower, any(char.islower() for char in password))


root = tk.Tk()
root.title("Password Security Measurer")
root.geometry("400x300")

tk.Label(root, text="Create Password: ", font=("Arial", 10, "bold")).pack(pady=20)
entry_password = tk.Entry(root, show= "*", width=30)
entry_password.pack(pady =5)
entry_password.bind("<KeyRelease>", check_password)

tk.Frame(root, height=2, bd = 1, relief = "sunken").pack(fill="x",padx=20, pady=25)

lbl_length = tk.Label(root, text="❌ At least 8 characters", fg="red")
lbl_length.pack(anchor="w", padx=40)

lbl_number = tk.Label(root, text="❌ At least 1 number", fg="red")
lbl_number.pack(anchor="w", padx=40)

lbl_upper = tk.Label(root, text="❌ At least 1 uppercase letter", fg="red")
lbl_upper.pack(anchor="w", padx=40)

lbl_lower = tk.Label(root, text="❌ At least 1 lowercase letter", fg="red")
lbl_lower.pack(anchor="w", padx=40)

lbl_special = tk.Label(root, text="❌ At least 1 special char", fg="red")
lbl_special.pack(anchor="w", padx=40)

root.mainloop()

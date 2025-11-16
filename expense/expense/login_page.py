import tkinter as tk
from tkinter import messagebox, font
import random
import hashlib
from db import get_connection  # Your MySQL connection helper
import welcome_screen           # Import the welcome screen module
import sign_up
from datetime import datetime

# ========== Configuration ==========
doodles = ['💰', '🏦', '💳', '₹', '¥', '🧮', '💱', '📊', '📈', '💲']
DOODLE_FONT = ("Segoe UI Emoji", 48, "bold")
DOODLE_COLOR = "#5b6ded"
BACKGROUND_COLOR = "white"
SPACING = 150
show_password = False

# ========== Login Function ==========
def login():
    email = email_entry.get().strip()
    password = password_entry.get()

    if not email or not password:
        messagebox.showwarning("Input Error", "Please enter both email and password.")
        return

    try:
        conn = get_connection()
        cursor = conn.cursor()
        hashed_pw = hashlib.sha256(password.encode()).hexdigest()
        cursor.execute("SELECT user_id, full_name FROM users WHERE email=%s AND password=%s",
                       (email, hashed_pw))
        user = cursor.fetchone()

        if user:
            messagebox.showinfo("Login", f"Welcome to CashCaddy, {user[1]}!")
            root.withdraw()  # Hide login window
            welcome_screen.open_welcome_screen(user[1])  # Call welcome screen function with user name
        else:
            messagebox.showerror("Login Failed", "Invalid email or password.")

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

# ========== Toggle Password ==========
def toggle_password():
    global show_password
    show_password = not show_password
    if show_password:
        toggle_btn.config(text="🙈")
        password_entry.config(show="")
    else:
        toggle_btn.config(text="👁️")
        password_entry.config(show="*")

# ========== Background Doodles ==========
def draw_doodles():
    canvas.delete("doodle")
    for y in range(0, screen_height, SPACING):
        for x in range(0, screen_width, SPACING):
            doodle = random.choice(doodles)
            canvas.create_text(
                x + random.randint(-30, 30),
                y + random.randint(-30, 30),
                text=doodle,
                font=DOODLE_FONT,
                fill=DOODLE_COLOR,
                tags="doodle",
                angle=random.randint(-15, 15)
            )

# ========== Main Window ==========
root = tk.Tk()
root.title("CashCaddy Login")
root.state("zoomed")
root.configure(bg=BACKGROUND_COLOR)

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

try:
    FONT_FAMILY = "Segoe UI" if "Segoe UI" in font.families() else "Helvetica"
except:
    FONT_FAMILY = "Helvetica"

title_font = font.Font(family=FONT_FAMILY, size=32, weight="bold")
label_font = font.Font(family=FONT_FAMILY, size=12, weight="bold")
entry_font = font.Font(family=FONT_FAMILY, size=14)
button_font = font.Font(family=FONT_FAMILY, size=14, weight="bold")
small_font = font.Font(family=FONT_FAMILY, size=11)

canvas = tk.Canvas(root, width=screen_width, height=screen_height, 
                  bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.pack(fill="both", expand=True)

container = tk.Frame(canvas, bg='#e0e0e0', bd=0)
container.place(relx=0.5, rely=0.5, anchor="center", width=500, height=600)

frame = tk.Frame(container, bg='white', bd=0)
frame.pack(padx=10, pady=10, fill="both", expand=True)
frame.grid_columnconfigure(0, weight=1)
frame.grid_rowconfigure(6, weight=1)

title = tk.Label(frame, text="Cash Caddy", font=title_font, bg="white", fg="#1c1c1c")
title.grid(row=0, column=0, pady=(20, 30), sticky="ew")

email_frame = tk.Frame(frame, bg="white")
email_frame.grid(row=1, column=0, padx=40, pady=(0, 20), sticky="ew")
tk.Label(email_frame, text="EMAIL", bg="white", fg="#5b6ded", font=label_font).pack(anchor="w", pady=(0, 5))
email_entry = tk.Entry(email_frame, font=entry_font, bd=0, highlightthickness=1,
                      highlightbackground="#cccccc", highlightcolor="#5b6ded")
email_entry.pack(fill="x", ipady=8)

password_frame = tk.Frame(frame, bg="white")
password_frame.grid(row=2, column=0, padx=40, pady=(0, 10), sticky="ew")
tk.Label(password_frame, text="PASSWORD", bg="white", fg="#5b6ded", font=label_font).pack(anchor="w", pady=(0, 5))

password_container = tk.Frame(password_frame, bg="white")
password_container.pack(fill="x")
password_entry = tk.Entry(password_container, font=entry_font, show="*", bd=0,
                         highlightthickness=1, highlightbackground="#cccccc", highlightcolor="#5b6ded")
password_entry.pack(fill="x", ipady=8)

toggle_btn = tk.Button(password_container, text="👁️", bg="white", relief="flat", 
                      command=toggle_password, cursor="hand2", bd=0, highlightthickness=0, font=entry_font)
toggle_btn.place(relx=1.0, x=-35, rely=0.5, anchor="center")

options_frame = tk.Frame(frame, bg="white")
options_frame.grid(row=3, column=0, padx=40, pady=10, sticky="ew")
tk.Checkbutton(options_frame, text="Remember Me", bg="white", font=small_font,
               selectcolor="white", activebackground="white").pack(side="left")
forgot_label = tk.Label(options_frame, text="Forgot Password?", fg="#5b6ded", bg="white", 
                       font=small_font, cursor="hand2")
forgot_label.pack(side="right")
forgot_label.bind("<Button-1>", lambda e: messagebox.showinfo("Info", "Password reset link sent to your email"))

signin_btn = tk.Button(frame, text="SIGN IN", bg="#5b6ded", fg="white", font=button_font,
                      command=login, bd=0, activebackground="#4a5acf", activeforeground="white", pady=8)
signin_btn.grid(row=4, column=0, padx=40, pady=(10, 20), sticky="ew")

bottom_frame = tk.Frame(frame, bg="white")
bottom_frame.grid(row=5, column=0, pady=(0, 20))
tk.Label(bottom_frame, text="Don't have an account?", bg="white", font=small_font).pack(side="left")
signup_label = tk.Label(bottom_frame, text="Sign Up", fg="#5b6ded", bg="white", 
                       font=small_font, cursor="hand2")
signup_label.pack(side="left", padx=5)

def open_signup(e):
    root.withdraw()
    signup_window = tk.Toplevel()
    signup_window.title("CashCaddy Sign Up")
    signup_window.state("zoomed")
    signup_window.configure(bg=BACKGROUND_COLOR)
    sign_up.create_signup_interface(signup_window, root)

signup_label.bind("<Button-1>", open_signup)

draw_doodles()
email_entry.focus()
root.mainloop()

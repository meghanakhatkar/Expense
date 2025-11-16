import tkinter as tk
from tkinter import messagebox, font
import random
import re
import hashlib
from db import get_connection  # Import DB connection
import mysql.connector

# Configuration
doodles = ['💰', '🏦', '💳', '₹', '¥', '🧮', '💱', '📊', '📈', '💲']
DOODLE_FONT = ("Segoe UI Emoji", 48, "bold")
DOODLE_COLOR = "#5b6ded"
BACKGROUND_COLOR = "white"
SPACING = 150

show_password = False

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

def toggle_password():
    global show_password
    show_password = not show_password
    if show_password:
        toggle_btn.config(text="🙈")
        password_entry.config(show="")
    else:
        toggle_btn.config(text="👁️")
        password_entry.config(show="*")

def validate_password(pw):
    if len(pw) < 8:
        return False
    if not re.search(r"[a-z]", pw):
        return False
    if not re.search(r"[A-Z]", pw):
        return False
    if not re.search(r"[^a-zA-Z0-9]", pw):
        return False
    return True

def signup():
    username = username_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()
    phone = phone_entry.get().strip()
    phone_code = country_var.get().split()[0]  # Extract "+XX"
    full_phone = phone_code + phone

    # --- Validation ---
    if not username or not email or not password or not phone:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    if not re.match(r"^[a-zA-Z0-9._%+-]+@gmail\.com$", email):
        messagebox.showerror("Email Error", "Please enter a valid Gmail address.")
        return

    if not re.match(r"^\+\d{1,3}\d{7,15}$", full_phone.replace(" ", "")):
        messagebox.showerror("Phone Error", "Please enter a valid phone number with correct digits.")
        return

    if not validate_password(password):
        messagebox.showerror(
            "Password Error",
            "Password must be at least 8 characters long, "
            "include one lowercase, one uppercase, and one special character."
        )
        return

    try:
        conn = get_connection()
        cursor = conn.cursor()
        hashed_pw = hashlib.sha256(password.encode()).hexdigest()

        cursor.execute("""
            INSERT INTO users (full_name, email, password, phone_number)
            VALUES (%s, %s, %s, %s)
        """, (username, email, hashed_pw, full_phone))

        conn.commit()
        messagebox.showinfo("Sign Up", f"Account created for {username}!")

    except mysql.connector.Error as err:
        if err.errno == 1062:
            messagebox.showerror("Error", "Email already exists.")
        else:
            messagebox.showerror("Database Error", str(err))
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def create_signup_interface(window, login_root):
    global root, canvas, screen_width, screen_height
    global username_entry, email_entry, password_entry, phone_entry, toggle_btn, country_var

    root = window
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    def on_closing():
        login_root.deiconify()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_closing)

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
    container.place(relx=0.5, rely=0.5, anchor="center", width=500, height=650)

    frame = tk.Frame(container, bg='white', bd=0)
    frame.pack(padx=10, pady=10, fill="both", expand=True)

    frame.grid_columnconfigure(0, weight=1)

    tk.Label(frame, text="Create Account",
             font=title_font, bg="white", fg="#1c1c1c").grid(row=0, column=0, pady=(20, 30))

    # Username
    username_frame = tk.Frame(frame, bg="white")
    username_frame.grid(row=1, column=0, padx=40, pady=(0, 15), sticky="ew")
    tk.Label(username_frame, text="USERNAME", bg="white", fg="#5b6ded", font=label_font).pack(anchor="w", pady=(0, 5))
    username_entry = tk.Entry(username_frame, font=entry_font, bd=0, highlightthickness=1,
                              highlightbackground="#cccccc", highlightcolor="#5b6ded")
    username_entry.pack(fill="x", ipady=8)

    # Email
    email_frame = tk.Frame(frame, bg="white")
    email_frame.grid(row=2, column=0, padx=40, pady=(0, 15), sticky="ew")
    tk.Label(email_frame, text="EMAIL", bg="white", fg="#5b6ded", font=label_font).pack(anchor="w", pady=(0, 5))
    email_entry = tk.Entry(email_frame, font=entry_font, bd=0, highlightthickness=1,
                           highlightbackground="#cccccc", highlightcolor="#5b6ded")
    email_entry.pack(fill="x", ipady=8)

    # Password
    password_frame = tk.Frame(frame, bg="white")
    password_frame.grid(row=3, column=0, padx=40, pady=(0, 15), sticky="ew")
    tk.Label(password_frame, text="PASSWORD", bg="white", fg="#5b6ded", font=label_font).pack(anchor="w", pady=(0, 5))

    password_container = tk.Frame(password_frame, bg="white")
    password_container.pack(fill="x")
    password_entry = tk.Entry(password_container, font=entry_font, show="*", bd=0,
                              highlightthickness=1, highlightbackground="#cccccc", highlightcolor="#5b6ded")
    password_entry.pack(side="left", fill="x", expand=True, ipady=8)

    toggle_btn = tk.Button(password_container, text="👁️", bg="white", relief="flat",
                           command=toggle_password, cursor="hand2", bd=0,
                           highlightthickness=0, font=entry_font)
    toggle_btn.pack(side="right", padx=(5, 0))

    # Phone with Country Code Dropdown
    phone_frame = tk.Frame(frame, bg="white")
    phone_frame.grid(row=4, column=0, padx=40, pady=(0, 15), sticky="ew")
    tk.Label(phone_frame, text="PHONE NUMBER", bg="white", fg="#5b6ded", font=label_font).pack(anchor="w", pady=(0, 5))

    phone_container = tk.Frame(phone_frame, bg="white")
    phone_container.pack(fill="x")

    country_codes = ["+91 (India)", "+1 (USA)", "+44 (UK)", "+61 (Australia)", "+81 (Japan)"]
    country_var = tk.StringVar(value=country_codes[0])

    # Custom styled OptionMenu
    country_menu = tk.OptionMenu(phone_container, country_var, *country_codes)
    country_menu.config(font=entry_font, bg="white", fg="#5b6ded", bd=1,
                        highlightthickness=1, highlightbackground="#cccccc", highlightcolor="#5b6ded",
                        activebackground="white", activeforeground="#5b6ded", relief="flat")
    country_menu["menu"].config(bg="white", fg="#5b6ded", font=entry_font,
                               activebackground="#5b6ded", activeforeground="white", bd=0)

    country_menu.pack(side="left", ipadx=10, ipady=8, padx=(0, 10))

    phone_entry = tk.Entry(phone_container, font=entry_font, bd=0, highlightthickness=1,
                           highlightbackground="#cccccc", highlightcolor="#5b6ded")
    phone_entry.pack(side="left", fill="x", expand=True, ipady=8)

    # Sign Up Button
    signup_btn = tk.Button(frame, text="SIGN UP", bg="#5b6ded", fg="white", font=button_font,
                           command=signup, bd=0, activebackground="#4a5acf",
                           activeforeground="white", pady=8)
    signup_btn.grid(row=5, column=0, padx=40, pady=(20, 10), sticky="ew")

    # Bottom frame for login redirect
    bottom_frame = tk.Frame(frame, bg="white")
    bottom_frame.grid(row=6, column=0, pady=(0, 20))
    tk.Label(bottom_frame, text="Already have an account?", bg="white", font=small_font).pack(side="left")
    login_label = tk.Label(bottom_frame, text="Sign In", fg="#5b6ded", bg="white", font=small_font, cursor="hand2")
    login_label.pack(side="left", padx=5)

    def open_login(e):
        root.destroy()
        login_root.deiconify()

    login_label.bind("<Button-1>", open_login)

    draw_doodles()
    username_entry.focus()

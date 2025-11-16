import tkinter as tk 
from tkinter import font
import random
from datetime import datetime

# Colors
DOODLE_COLOR = "#5b6ded"
CARD_COLOR = "#8da1f5"
SECONDARY_COLOR = "#fcfcfc"
BACKGROUND_COLOR = "#f5f7ff"
doodles = ['💰', '🏦', '💳', '₹', '¥', '🧮', '💱', '📊', '📈', '💲']
DOODLE_FONT = ("Segoe UI Emoji", 40, "bold")
SPACING_X = 120
SPACING_Y = 120

def draw_doodles(canvas, width, height):
    margin_x = 40
    margin_y = 20
    for y in range(margin_y, height // 2 - margin_y, SPACING_Y):
        for x in range(margin_x, width - margin_x, SPACING_X):
            doodle = random.choice(doodles)
            canvas.create_text(x, y, text=doodle, font=DOODLE_FONT, fill=DOODLE_COLOR)

def get_fitting_font(canvas, text, target_width, base_size=38, min_size=12):
    """Shrink font size until text fits in target_width"""
    for size in range(base_size, min_size - 1, -1):
        test_font = font.Font(family=FONT_FAMILY, size=size, weight="bold")
        if test_font.measure(text) <= target_width:
            return test_font
    return font.Font(family=FONT_FAMILY, size=min_size, weight="bold")

def open_welcome_screen(user_name, currency_logo='₹'):
    root = tk.Toplevel()
    root.title("CashCaddy Welcome")

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    adjusted_height = screen_height - 80
    root.geometry(f"{screen_width}x{screen_height}")

    # Fonts
    global FONT_FAMILY
    try:
        FONT_FAMILY = "Segoe UI" if "Segoe UI" in font.families() else "Helvetica"
    except:
        FONT_FAMILY = "Helvetica"

    small_text_font = font.Font(family=FONT_FAMILY, size=16)
    title_font = font.Font(family=FONT_FAMILY, size=32, weight="bold")
    subtitle_font = font.Font(family=FONT_FAMILY, size=14, slant="italic")
    body_font = font.Font(family=FONT_FAMILY, size=12)
    button_font = font.Font(family=FONT_FAMILY, size=12, weight="bold")
    date_font = font.Font(family=FONT_FAMILY, size=22)
    currency_font = font.Font(family=FONT_FAMILY, size=100, weight="bold")

    # Canvas
    canvas = tk.Canvas(root, width=screen_width, height=adjusted_height, bg=BACKGROUND_COLOR, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    draw_doodles(canvas, screen_width, adjusted_height)

    # Bottom layout
    bottom_height = adjusted_height // 2
    bottom_frame = tk.Frame(canvas, bg=BACKGROUND_COLOR, width=screen_width, height=bottom_height)
    canvas.create_window(screen_width // 2, adjusted_height - (bottom_height // 2), window=bottom_frame, anchor="center")

    bottom_frame.grid_columnconfigure(0, weight=1)
    bottom_frame.grid_columnconfigure(1, weight=1)

    # Left frame
    left_frame = tk.Frame(bottom_frame, bg=BACKGROUND_COLOR)
    left_frame.grid(row=0, column=0, sticky="nsew", padx=(100, 0), pady=20)

    tk.Label(left_frame, text="Manage your finances with",
             font=small_text_font, fg="black", bg=BACKGROUND_COLOR, anchor="w").pack(fill="x", pady=(10, 0))

    tk.Label(left_frame, text="CashCaddy",
             font=title_font, fg=DOODLE_COLOR, bg=BACKGROUND_COLOR, anchor="w").pack(fill="x")

    tk.Label(left_frame, text="Turning Expenses into Insights",
             font=subtitle_font, fg="gray", bg=BACKGROUND_COLOR, anchor="w").pack(fill="x", pady=(0, 20))

    tk.Label(left_frame, text="Gain control of your spending! Our smart tracker turns your expenses into\n"
                              "valuable insights to help you save more.",
             font=body_font, fg="black", bg=BACKGROUND_COLOR, anchor="w", justify="left").pack(fill="x")

    tk.Button(left_frame, text="Get Started", bg=DOODLE_COLOR, fg="white",
              font=button_font, relief="flat", padx=20, pady=10).pack(anchor="w", pady=20)

    # Right frame (card)
    card_width = 550
    right_frame = tk.Frame(bottom_frame, bg=CARD_COLOR, width=card_width, height=380)
    right_frame.grid(row=0, column=1, sticky="nsew", padx=(80, 100), pady=20)
    right_frame.grid_propagate(False)

    welcome_text = f"Welcome, {user_name}"
    adaptive_font = get_fitting_font(canvas, welcome_text, target_width=card_width - 40)

    tk.Label(right_frame, text=welcome_text,
             font=adaptive_font, fg=SECONDARY_COLOR, bg=CARD_COLOR).place(relx=0.5, rely=0.3, anchor="center")

    today = datetime.now().strftime("%d %B, %Y")
    tk.Label(right_frame, text=today,
             font=date_font, fg=SECONDARY_COLOR, bg=CARD_COLOR).place(relx=0.5, rely=0.45, anchor="center")

    tk.Label(right_frame, text=currency_logo,
             font=currency_font, fg=SECONDARY_COLOR, bg=CARD_COLOR).place(relx=0.5, rely=0.82, anchor="center")

    root.mainloop()

import tkinter as tk
from tkinter import colorchooser

# ==========================
# פונקציות
# ==========================

def change_color(color):
    root.configure(bg=color)
    title_label.configure(bg=color)
    status_label.configure(
        text=f"Current Color: {color}",
        bg=color
    )

def choose_custom_color():
    color = colorchooser.askcolor(
        title="Choose Color"
    )[1]

    if color:
        change_color(color)

# ==========================
# חלון ראשי
# ==========================

root = tk.Tk()

root.title("Actuarial Dashboard GUI")
root.geometry("700x500")
root.configure(bg="white")

# ==========================
# כותרת
# ==========================

title_label = tk.Label(
    root,
    text="Actuarial Insurance System",
    font=("Arial", 20, "bold"),
    bg="white"
)

title_label.pack(pady=20)

# ==========================
# מסגרת כפתורים
# ==========================

button_frame = tk.Frame(
    root,
    bg="white"
)

button_frame.pack(pady=20)

# ==========================
# כפתורי צבע
# ==========================

colors = [
    ("Blue", "#4A90E2"),
    ("Green", "#50C878"),
    ("Red", "#E74C3C"),
    ("Orange", "#F39C12"),
    ("Purple", "#9B59B6"),
    ("Gray", "#BDC3C7")
]

for name, color in colors:

    btn = tk.Button(
        button_frame,
        text=name,
        width=12,
        height=2,
        bg=color,
        fg="white",
        command=lambda c=color: change_color(c)
    )

    btn.pack(
        side=tk.LEFT,
        padx=5
    )

# ==========================
# צבע מותאם אישית
# ==========================

custom_btn = tk.Button(
    root,
    text="Choose Custom Color",
    font=("Arial", 12),
    command=choose_custom_color
)

custom_btn.pack(pady=15)

# ==========================
# סטטוס
# ==========================

status_label = tk.Label(
    root,
    text="Current Color: White",
    font=("Arial", 14),
    bg="white"
)

status_label.pack(pady=20)

# ==========================
# כפתור יציאה
# ==========================

exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="#2C3E50",
    fg="white",
    width=15,
    command=root.destroy
)

exit_btn.pack(
    side=tk.BOTTOM,
    pady=30
)

# ==========================
# הפעלה
# ==========================

root.mainloop()
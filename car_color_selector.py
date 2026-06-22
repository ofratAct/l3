import tkinter as tk
from tkinter import colorchooser

# ==========================
# הגדרות
# ==========================

BACKGROUND = "#EAF0F7"
ROAD_COLOR = "#4C4C4C"
WINDOW_COLOR = "#C7D8E0"
GRILLE_COLOR = "#1E1E1E"
BORDER_COLOR = "#000000"

# ==========================
# פונקציות
# ==========================

def draw_car(color):
    canvas.delete("all")

    # רקע
    canvas.create_rectangle(0, 0, 600, 300, fill=BACKGROUND, outline="")
    canvas.create_rectangle(0, 210, 600, 300, fill=ROAD_COLOR, outline="")

    # גלגלים
    canvas.create_oval(100, 210, 170, 280, fill="#0F0F0F", outline=BORDER_COLOR, width=2)
    canvas.create_oval(430, 210, 500, 280, fill="#0F0F0F", outline=BORDER_COLOR, width=2)
    canvas.create_oval(112, 222, 158, 268, fill="#B5B5B5", outline="")
    canvas.create_oval(442, 222, 488, 268, fill="#B5B5B5", outline="")

    # גוף המכונית
    canvas.create_polygon(
        70, 170, 130, 120, 220, 100, 420, 100, 490, 130,
        535, 170, 535, 190, 500, 190, 480, 210, 130, 210,
        100, 190, 70, 190,
        fill=color,
        outline=BORDER_COLOR,
        width=3
    )

    # גג/חלק עליון וקווי BYD
    canvas.create_polygon(
        140, 110, 230, 90, 385, 90, 455, 110,
        455, 145, 395, 140, 250, 140, 150, 145,
        fill="#E8E8E8",
        outline=BORDER_COLOR,
        width=2
    )

    # חלונות
    canvas.create_rectangle(155, 115, 245, 145, fill=WINDOW_COLOR, outline=BORDER_COLOR, width=2)
    canvas.create_rectangle(255, 115, 345, 145, fill=WINDOW_COLOR, outline=BORDER_COLOR, width=2)
    canvas.create_rectangle(355, 115, 430, 145, fill=WINDOW_COLOR, outline=BORDER_COLOR, width=2)

    # סבכה קדמית
    canvas.create_rectangle(210, 145, 395, 170, fill=GRILLE_COLOR, outline="", width=0)
    canvas.create_rectangle(220, 146, 385, 149, fill="#8A8A8A", outline="")
    canvas.create_line(245, 146, 245, 170, fill="#DADADA", width=2)
    canvas.create_line(300, 146, 300, 170, fill="#DADADA", width=2)
    canvas.create_line(355, 146, 355, 170, fill="#DADADA", width=2)

    # פנסים
    canvas.create_oval(95, 165, 115, 182, fill="#F8F4A2", outline=BORDER_COLOR, width=1)
    canvas.create_oval(490, 165, 510, 182, fill="#F8F4A2", outline=BORDER_COLOR, width=1)

    # קווי עיצוב
    canvas.create_line(150, 120, 185, 90, fill="#999999", width=2)
    canvas.create_line(420, 120, 385, 90, fill="#999999", width=2)


def change_color(name, color):
    draw_car(color)
    status_label.configure(
        text=f"Selected Car Color: {name}",
        bg=BACKGROUND
    )


def choose_custom_color():
    chosen = colorchooser.askcolor(title="Choose Color")[1]
    if chosen:
        change_color("Custom", chosen)

# ==========================
# חלון ראשי
# ==========================

root = tk.Tk()
root.title("Car Color Selector")
root.geometry("650x520")
root.configure(bg=BACKGROUND)
root.resizable(False, False)

# ==========================
# כותרת
# ==========================

title_label = tk.Label(
    root,
    text="Car Color Selection",
    font=("Arial", 18, "bold"),
    bg=BACKGROUND,
    fg="#1F2D3D"
)
title_label.pack(pady=15)

# ==========================
# תצוגת מכונית
# ==========================

canvas = tk.Canvas(root, width=600, height=300, bg=BACKGROUND, highlightthickness=0)
canvas.pack(pady=5)

# ==========================
# מסגרת כפתורים
# ==========================

button_frame = tk.Frame(root, bg=BACKGROUND)
button_frame.pack(pady=10)

# ==========================
# כפתורי צבע
# ==========================

colors = [
    ("Black", "#000000"),
    ("White", "#FFFFFF"),
    ("Blue", "#4A90E2"),
    ("Navy", "#1F3A5F"),
    ("Gray", "#7F8C8D"),
    ("Teal", "#2AA198")
]

for name, color in colors:
    btn = tk.Button(
        button_frame,
        text=name,
        width=10,
        height=2,
        bg=color,
        fg="white" if color != "#FFFFFF" else "black",
        relief="raised",
        command=lambda n=name, c=color: change_color(n, c)
    )
    btn.pack(side=tk.LEFT, padx=5)

# ==========================
# צבע מותאם אישית
# ==========================

custom_btn = tk.Button(
    root,
    text="Choose Custom Color",
    font=("Arial", 11),
    command=choose_custom_color
)
custom_btn.pack(pady=8)

# ==========================
# סטטוס
# ==========================

status_label = tk.Label(
    root,
    text="Selected Car Color: Black",
    font=("Arial", 12),
    bg=BACKGROUND,
    fg="#1F2D3D"
)
status_label.pack(pady=8)

# ==========================
# כפתור יציאה
# ==========================

exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 11, "bold"),
    bg="#2C3E50",
    fg="white",
    width=12,
    command=root.destroy
)
exit_btn.pack(side=tk.BOTTOM, pady=15)

# ==========================
# הפעלה
# ==========================

draw_car(colors[0][1])
root.mainloop()
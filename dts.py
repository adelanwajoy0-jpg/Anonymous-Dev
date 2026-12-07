
import tkinter as tk
import random

WIDTH = 800
HEIGHT = 500

root = tk.Tk()
root.title("JOYCODES | ANONYMOUS DEV")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg="#050510")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#050510",
    highlightthickness=0
)
canvas.pack()

# Digital rain
columns = WIDTH // 20
drops = [random.randint(-30, 0) for _ in range(columns)]

characters = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def animate_rain():
    canvas.delete("rain")

    for i in range(columns):
        x = i * 20
        y = drops[i] * 20

        char = random.choice(characters)

        canvas.create_text(
            x, y,
            text=char,
            fill=random.choice(["#00ff99", "#00cc77", "#008844"]),
            font=("Consolas", 13, "bold"),
            tags="rain"
        )

        drops[i] += 1

        if y > HEIGHT and random.random() > 0.97:
            drops[i] = random.randint(-20, 0)

    root.after(60, animate_rain)


# Animated title
colors = ["#00ffff", "#ff00ff", "#00ff99", "#ffffff"]
color_index = 0

title = canvas.create_text(
    WIDTH // 2,
    HEIGHT // 2 - 30,
    text="ANONYMOUS DEV",
    font=("Arial", 35, "bold"),
    fill="#00ffff"
)

subtitle = canvas.create_text(
    WIDTH // 2,
    HEIGHT // 2 + 30,
    text="WELCOME TO THE DIGITAL WORLD",
    font=("Consolas", 13),
    fill="white"
)

def animate_title():
    global color_index

    canvas.itemconfig(
        title,
        fill=colors[color_index]
    )

    color_index = (color_index + 1) % len(colors)

    root.after(400, animate_title)


animate_rain()
animate_title()

root.mainloop()

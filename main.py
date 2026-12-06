import tkinter as tk
from PIL import Image, ImageTk
from auth import open_auth_window
import os

window = tk.Tk()
window.title("AutoService")
window.state("zoomed")
window.configure(bg="black")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

window.iconbitmap(
    os.path.join(BASE_DIR, "autoservice.ico")
)


image = Image.open("images/car.png")

background = tk.Label(window, bg="black")
background.place(x=0, y=0, relwidth=1, relheight=1)

background_photo = None


def resize_background():

    global background_photo

    width = window.winfo_width()
    height = window.winfo_height()

    if width > 1 and height > 1:

        new_image = image.resize((width, height))
        background_photo = ImageTk.PhotoImage(new_image)

        background.config(image=background_photo)


window.after(300, lambda: resize_background())



panel = tk.Frame(
    window,
    bg="black",
    width=550,
    height=400
)
panel.place(relx=0.5, rely=0.5, anchor="center")
panel.pack_propagate(False)



title = tk.Label(
    panel,
    text="AutoService",
    font=("Arial", 34, "bold"),
    bg="black",
    fg="red"
)
title.pack(pady=30)



line = tk.Frame(
    panel,
    bg="red",
    height=3,
    width=180
)
line.pack(pady=5)



welcome = tk.Label(
    panel,
    text="Добро пожаловать!",
    font=("Arial", 23, "bold"),
    bg="black",
    fg="white"
)
welcome.pack(pady=25)



description = tk.Label(
    panel,
    text="Управляйте автомобилями, услугами и заказами\n"
         "в одном удобном приложении.",
    font=("Arial", 12),
    bg="black",
    fg="lightgray"
)
description.pack(pady=10)



slogan = tk.Label(
    panel,
    text="Качество • Надёжность • Забота об автомобиле",
    font=("Arial", 10),
    bg="black",
    fg="lightgray"
)
slogan.pack(pady=10)



login_button = tk.Button(
    panel,
    text="Войти в аккаунт",
    font=("Arial", 13, "bold"),
    bg="red",
    fg="white",
    width=22,
    height=2,
    command=open_auth_window
)
login_button.pack(pady=20)



footer = tk.Label(
    window,
    text="AutoService © 2026",
    font=("Arial", 10),
    bg="black",
    fg="white"
)
footer.place(relx=0.5, rely=0.97, anchor="center")


window.mainloop()

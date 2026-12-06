import tkinter as tk
from tkinter import messagebox

from database import register_user, login_user
from client import open_client_window
from mechanic import open_mechanic_window


def open_auth_window():

    auth_window = tk.Toplevel()
    auth_window.title("AutoService - Авторизация")
    auth_window.geometry("500x450")
    auth_window.configure(bg="black")

    title = tk.Label(
        auth_window,
        text="AutoService",
        font=("Arial", 24, "bold"),
        bg="black",
        fg="red"
    )
    title.pack(pady=25)

    subtitle = tk.Label(
        auth_window,
        text="Вход в аккаунт",
        font=("Arial", 16),
        bg="black",
        fg="white"
    )
    subtitle.pack(pady=10)

    tk.Label(
        auth_window,
        text="Логин:",
        bg="black",
        fg="white"
    ).pack()

    username_entry = tk.Entry(auth_window, font=("Arial", 12))
    username_entry.pack(pady=5)

    tk.Label(
        auth_window,
        text="Пароль:",
        bg="black",
        fg="white"
    ).pack()

    password_entry = tk.Entry(
        auth_window,
        font=("Arial", 12),
        show="*"
    )
    password_entry.pack(pady=5)

    def login():

        username = username_entry.get().strip().title()
        password = password_entry.get()

        if username == "" or password == "":
            messagebox.showwarning(
                "Ошибка",
                "Заполните все поля!"
            )
            return

        user = login_user(username, password)

        if user:

            # Используем настоящий логин из базы данных
            actual_username = user["username"]

            messagebox.showinfo(
                "Успешно",
                f"Добро пожаловать, {actual_username.title()}!"
            )

            auth_window.destroy()

            if user["role"] == "mechanic":
                open_mechanic_window(actual_username)
            else:
                open_client_window(actual_username)

        else:
            messagebox.showerror(
                "Ошибка",
                "Неправильный логин или пароль!"
            )

    def open_registration():

        registration_window = tk.Toplevel(auth_window)
        registration_window.title("Регистрация")
        registration_window.geometry("400x400")
        registration_window.configure(bg="black")

        tk.Label(
            registration_window,
            text="Регистрация",
            font=("Arial", 22, "bold"),
            bg="black",
            fg="red"
        ).pack(pady=25)

        tk.Label(
            registration_window,
            text="Придумайте логин:",
            bg="black",
            fg="white"
        ).pack()

        new_username = tk.Entry(
            registration_window,
            font=("Arial", 12)
        )
        new_username.pack(pady=5)

        tk.Label(
            registration_window,
            text="Придумайте пароль:",
            bg="black",
            fg="white"
        ).pack()

        new_password = tk.Entry(
            registration_window,
            font=("Arial", 12),
            show="*"
        )
        new_password.pack(pady=5)

        def registration():

            username = new_username.get().strip().title()
            password = new_password.get()

            if username == "" or password == "":
                messagebox.showwarning(
                    "Ошибка",
                    "Заполните все поля!"
                )
                return

            if len(password) < 6:
                messagebox.showwarning(
                    "Ошибка",
                    "Пароль должен содержать минимум 6 символов!"
                )
                return

            if register_user(username, password):

                messagebox.showinfo(
                    "Успешно",
                    f"Аккаунт {username} успешно создан!"
                )

                registration_window.destroy()

            else:
                messagebox.showerror(
                    "Ошибка",
                    "Такой логин уже существует!"
                )

        tk.Button(
            registration_window,
            text="Зарегистрироваться",
            font=("Arial", 11),
            bg="red",
            fg="white",
            command=registration
        ).pack(pady=25)

    tk.Button(
        auth_window,
        text="Войти",
        font=("Arial", 12),
        bg="red",
        fg="white",
        width=20,
        command=login
    ).pack(pady=15)

    tk.Button(
        auth_window,
        text="Регистрация",
        font=("Arial", 12),
        bg="gray",
        fg="white",
        width=20,
        command=open_registration
    ).pack()

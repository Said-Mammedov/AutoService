import tkinter as tk
from tkinter import messagebox

from ai_assistant import open_ai_window

from database import (
    add_car,
    get_user_cars,
    load_services,
    create_order,
    get_user_orders,
    update_car,
    delete_car,
    calculate_order_total
)


def open_client_window(username):

    client_window = tk.Toplevel()
    client_window.title("AutoService - Личный кабинет")
    client_window.geometry("900x700")
    client_window.configure(bg="black")



    tk.Label(
        client_window,
        text="AutoService",
        font=("Arial", 26, "bold"),
        bg="black",
        fg="red"
    ).pack(pady=15)

    tk.Label(
        client_window,
        text=f"Добро пожаловать, {username}!",
        font=("Arial", 18, "bold"),
        bg="black",
        fg="white"
    ).pack(pady=10)

    menu_frame = tk.Frame(client_window, bg="black")
    menu_frame.pack(pady=20)



    def show_cars():

        cars_window = tk.Toplevel(client_window)
        cars_window.title("Мои автомобили")
        cars_window.geometry("600x550")
        cars_window.configure(bg="black")

        tk.Label(
            cars_window,
            text="Мои автомобили",
            font=("Arial", 22, "bold"),
            bg="black",
            fg="red"
        ).pack(pady=20)

        cars_list = tk.Listbox(
            cars_window,
            width=60,
            height=10,
            font=("Arial", 11)
        )
        cars_list.pack(pady=10)

        def update_cars_list():

            cars_list.delete(0, tk.END)
            cars = get_user_cars(username)

            if not cars:
                cars_list.insert(tk.END, "У вас пока нет автомобилей")
                return

            for car in cars:
                cars_list.insert(
                    tk.END,
                    f"{car['brand']} {car['model']} | "
                    f"{car['year']} | {car['plate']}"
                )


        def edit_car():

            selection = cars_list.curselection()

            if not selection:
                messagebox.showwarning("Ошибка", "Выберите автомобиль!")
                return

            cars = get_user_cars(username)
            car_index = selection[0]

            if car_index >= len(cars):
                return

            car = cars[car_index]

            edit_window = tk.Toplevel(cars_window)
            edit_window.title("Редактирование автомобиля")
            edit_window.geometry("400x400")
            edit_window.configure(bg="black")

            tk.Label(
                edit_window,
                text="Редактировать автомобиль",
                font=("Arial", 18, "bold"),
                bg="black",
                fg="red"
            ).pack(pady=15)

            entries = {}

            fields = [
                ("Марка:", "brand"),
                ("Модель:", "model"),
                ("Год:", "year"),
                ("Номер:", "plate")
            ]

            for label_text, field in fields:

                tk.Label(
                    edit_window,
                    text=label_text,
                    bg="black",
                    fg="white"
                ).pack()

                entry = tk.Entry(edit_window, font=("Arial", 12))
                entry.pack(pady=5)
                entry.insert(0, car[field])

                entries[field] = entry

            def save_changes():

                brand = entries["brand"].get().strip()
                model = entries["model"].get().strip()
                year = entries["year"].get().strip()
                plate = entries["plate"].get().strip()

                if not brand or not model or not year or not plate:
                    messagebox.showwarning("Ошибка", "Заполните все поля!")
                    return

                if not year.isdigit() or not 1886 <= int(year) <= 2026:
                    messagebox.showwarning("Ошибка", "Неправильный год выпуска!")
                    return

                update_car(
                    username,
                    car_index,
                    brand,
                    model,
                    year,
                    plate
                )

                update_cars_list()
                edit_window.destroy()

                messagebox.showinfo("Успешно", "Автомобиль обновлён!")

            tk.Button(
                edit_window,
                text="Сохранить изменения",
                bg="red",
                fg="white",
                command=save_changes
            ).pack(pady=20)


        def remove_car():

            selection = cars_list.curselection()

            if not selection:
                messagebox.showwarning("Ошибка", "Выберите автомобиль!")
                return

            car_index = selection[0]
            cars = get_user_cars(username)

            if car_index >= len(cars):
                return

            answer = messagebox.askyesno(
                "Удаление",
                "Вы действительно хотите удалить автомобиль?"
            )

            if answer:
                delete_car(username, car_index)
                update_cars_list()

                messagebox.showinfo("Успешно", "Автомобиль удалён!")

        tk.Button(
            cars_window,
            text="Редактировать автомобиль",
            bg="gray",
            fg="white",
            width=25,
            command=edit_car
        ).pack(pady=5)

        tk.Button(
            cars_window,
            text="Удалить автомобиль",
            bg="red",
            fg="white",
            width=25,
            command=remove_car
        ).pack(pady=5)


        fields = [
            ("Марка:", "brand"),
            ("Модель:", "model"),
            ("Год выпуска:", "year"),
            ("Регистрационный номер:", "plate")
        ]

        entries = {}

        for label_text, field in fields:

            tk.Label(
                cars_window,
                text=label_text,
                bg="black",
                fg="white"
            ).pack()

            entry = tk.Entry(cars_window, font=("Arial", 12))
            entry.pack(pady=5)

            entries[field] = entry

        def save_new_car():

            brand = entries["brand"].get().strip()
            model = entries["model"].get().strip()
            year = entries["year"].get().strip()
            plate = entries["plate"].get().strip()

            if not brand or not model or not year or not plate:
                messagebox.showwarning("Ошибка", "Заполните все поля!")
                return

            if not year.isdigit():
                messagebox.showwarning("Ошибка", "Год должен содержать только цифры!")
                return

            if int(year) < 1886 or int(year) > 2026:
                messagebox.showwarning("Ошибка", "Проверьте год выпуска автомобиля!")
                return

            add_car(username, brand, model, year, plate)

            messagebox.showinfo("Успешно", "Автомобиль добавлен!")

            for entry in entries.values():
                entry.delete(0, tk.END)

            update_cars_list()

        tk.Button(
            cars_window,
            text="Добавить автомобиль",
            font=("Arial", 12),
            bg="red",
            fg="white",
            width=22,
            command=save_new_car
        ).pack(pady=15)

        update_cars_list()



    def show_services():

        services_window = tk.Toplevel(client_window)
        services_window.title("Услуги и цены")
        services_window.geometry("550x450")
        services_window.configure(bg="black")

        tk.Label(
            services_window,
            text="Услуги автосервиса",
            font=("Arial", 22, "bold"),
            bg="black",
            fg="red"
        ).pack(pady=20)

        services_list = tk.Listbox(
            services_window,
            width=55,
            height=12,
            font=("Arial", 12)
        )
        services_list.pack(pady=20)

        services = load_services()

        for service in services:
            services_list.insert(
                tk.END,
                f"{service['name']} — {service['price']} манат"
            )

        if not services:
            services_list.insert(tk.END, "Пока нет доступных услуг.")



    def create_new_order():

        cars = get_user_cars(username)
        services = load_services()

        if not cars:
            messagebox.showwarning("Ошибка", "Сначала добавьте автомобиль!")
            return

        if not services:
            messagebox.showwarning("Ошибка", "Нет доступных услуг!")
            return

        order_window = tk.Toplevel(client_window)
        order_window.title("Создание заявки")
        order_window.geometry("500x450")
        order_window.configure(bg="black")

        tk.Label(
            order_window,
            text="Новая заявка",
            font=("Arial", 22, "bold"),
            bg="black",
            fg="red"
        ).pack(pady=20)

        tk.Label(
            order_window,
            text="Выберите автомобиль:",
            bg="black",
            fg="white",
            font=("Arial", 12)
        ).pack(pady=5)

        car_options = []

        for car in cars:
            car_options.append(
                f"{car['brand']} {car['model']} | {car['plate']}"
            )

        car_var = tk.StringVar(value=car_options[0])

        tk.OptionMenu(
            order_window,
            car_var,
            *car_options
        ).pack(pady=5)

        tk.Label(
            order_window,
            text="Выберите услугу:",
            bg="black",
            fg="white",
            font=("Arial", 12)
        ).pack(pady=10)

        service_options = []

        for service in services:
            service_options.append(
                f"{service['name']} — {service['price']} манат"
            )

        service_var = tk.StringVar(value=service_options[0])

        tk.OptionMenu(
            order_window,
            service_var,
            *service_options
        ).pack(pady=5)

        def send_order():

            selected_car_index = car_options.index(car_var.get())
            selected_service_index = service_options.index(service_var.get())

            car = cars[selected_car_index]
            service = services[selected_service_index]

            car_name = (
                f"{car['brand']} {car['model']} "
                f"({car['plate']})"
            )

            create_order(
                username,
                car_name,
                service["name"],
                service["price"]
            )

            messagebox.showinfo("Успешно", "Ваша заявка отправлена!")
            order_window.destroy()

        tk.Button(
            order_window,
            text="Отправить заявку",
            font=("Arial", 12),
            bg="red",
            fg="white",
            width=22,
            command=send_order
        ).pack(pady=35)



    def show_orders():

        orders_window = tk.Toplevel(client_window)
        orders_window.title("Мои заказы")
        orders_window.geometry("750x550")
        orders_window.configure(bg="black")

        tk.Label(
            orders_window,
            text="Мои заказы",
            font=("Arial", 22, "bold"),
            bg="black",
            fg="red"
        ).pack(pady=20)

        orders_list = tk.Listbox(
            orders_window,
            width=90,
            height=12,
            font=("Arial", 10)
        )
        orders_list.pack(pady=10)

        def update_orders_list():

            orders_list.delete(0, tk.END)

            orders = get_user_orders(username)

            if not orders:
                orders_list.insert(tk.END, "У вас пока нет заказов.")
                return

            for order in orders:
                orders_list.insert(
                    tk.END,
                    f"Заказ №{order['id']} | "
                    f"{order['car']} | "
                    f"{order['service']} | "
                    f"{order['status']}"
                )


        def show_order_details():

            selection = orders_list.curselection()

            if not selection:
                messagebox.showwarning("Ошибка", "Выберите заказ!")
                return

            orders = get_user_orders(username)

            if selection[0] >= len(orders):
                return

            order = orders[selection[0]]

            details_window = tk.Toplevel(orders_window)
            details_window.title("Информация о заказе")
            details_window.geometry("650x750")
            details_window.configure(bg="black")

            canvas = tk.Canvas(
                details_window,
                bg="black",
                highlightthickness=0
            )
            scrollbar = tk.Scrollbar(
                details_window,
                orient="vertical",
                command=canvas.yview
            )

            content_frame = tk.Frame(canvas, bg="black")

            content_frame.bind(
                "<Configure>",
                lambda event: canvas.configure(
                    scrollregion=canvas.bbox("all")
                )
            )

            canvas.create_window(
                (0, 0),
                window=content_frame,
                anchor="nw"
            )

            canvas.configure(yscrollcommand=scrollbar.set)

            scrollbar.pack(side="right", fill="y")
            canvas.pack(side="left", fill="both", expand=True)

            def add_section(text):

                tk.Label(
                    content_frame,
                    text=text,
                    font=("Arial", 13, "bold"),
                    bg="black",
                    fg="red"
                ).pack(anchor="w", padx=20, pady=7)

            def add_text(text):

                tk.Label(
                    content_frame,
                    text=text,
                    font=("Arial", 11),
                    bg="black",
                    fg="white",
                    justify="left",
                    wraplength=550
                ).pack(anchor="w", padx=25, pady=3)

            tk.Label(
                content_frame,
                text=f"Заказ №{order['id']}",
                font=("Arial", 20, "bold"),
                bg="black",
                fg="red"
            ).pack(pady=15)

            add_section("Информация о заказе")

            add_text(f"Автомобиль: {order['car']}")
            add_text(f"Услуга: {order['service']}")
            add_text(
                f"Стоимость услуги: "
                f"{order.get('service_price', 0)} манат"
            )
            add_text(f"Статус: {order['status']}")

            add_section("Результат осмотра")

            inspection = order.get("inspection", "")

            if inspection:
                add_text(inspection)
            else:
                add_text("Механик пока не оставил замечаний.")

            add_section("Ремонтные работы")

            tasks = order.get("tasks", [])
            completed = 0

            if tasks:

                for task in tasks:

                    task_name = task.get("name", "")
                    task_price = task.get("price", 0)
                    task_status = task.get(
                        "status",
                        "Ожидает выполнения"
                    )

                    add_text(
                        f"{task_name} | "
                        f"{task_price} манат | "
                        f"{task_status}"
                    )

                    if task_status == "Выполнена":
                        completed += 1

            else:
                add_text("Пока нет ремонтных работ.")

            total_tasks = len(tasks)

            if total_tasks > 0:
                progress = int(
                    (completed / total_tasks) * 100
                )
            else:
                progress = 0

            add_text(f"Прогресс ремонта: {progress}%")
            add_text(
                f"Выполнено: {completed} из {total_tasks} работ"
            )

            add_section("Использованные запчасти")

            parts = order.get("parts", [])

            if parts:

                for part in parts:

                    part_name = part.get("name", "")
                    part_price = part.get("price", 0)

                    add_text(
                        f"{part_name} — {part_price} манат"
                    )

            else:
                add_text("Механик пока не добавил запчасти.")

            add_section("Итоговая стоимость")

            total_price = calculate_order_total(order)

            tk.Label(
                content_frame,
                text=f"{total_price} манат",
                font=("Arial", 18, "bold"),
                bg="black",
                fg="red"
            ).pack(anchor="w", padx=25, pady=10)

        tk.Button(
            orders_window,
            text="Подробнее о заказе",
            font=("Arial", 12),
            bg="red",
            fg="white",
            width=22,
            command=show_order_details
        ).pack(pady=10)

        tk.Button(
            orders_window,
            text="Обновить список",
            font=("Arial", 11),
            bg="gray",
            fg="white",
            width=22,
            command=update_orders_list
        ).pack(pady=5)

        tk.Button(
            orders_window,
            text="Создать заявку",
            font=("Arial", 12),
            bg="red",
            fg="white",
            width=22,
            command=create_new_order
        ).pack(pady=10)

        update_orders_list()



    def show_order_history():

        history_window = tk.Toplevel(client_window)
        history_window.title("История заказов")
        history_window.geometry("750x500")
        history_window.configure(bg="black")

        tk.Label(
            history_window,
            text="История заказов",
            font=("Arial", 22, "bold"),
            bg="black",
            fg="red"
        ).pack(pady=20)

        history_list = tk.Listbox(
            history_window,
            width=90,
            height=15,
            font=("Arial", 10)
        )
        history_list.pack(pady=15)

        def update_history():

            history_list.delete(0, tk.END)

            orders = get_user_orders(username)
            history = []

            for order in orders:

                if order["status"] in ["Завершена", "Отклонена"]:
                    history.append(order)

            if not history:
                history_list.insert(
                    tk.END,
                    "История заказов пока пуста."
                )
                return

            for order in history:

                history_list.insert(
                    tk.END,
                    f"Заказ №{order['id']} | "
                    f"{order['car']} | "
                    f"{order['service']} | "
                    f"{order['status']}"
                )

        def show_history_details():

            selection = history_list.curselection()

            if not selection:
                messagebox.showwarning(
                    "Ошибка",
                    "Выберите заказ!"
                )
                return

            orders = get_user_orders(username)
            history = []

            for order in orders:

                if order["status"] in ["Завершена", "Отклонена"]:
                    history.append(order)

            if selection[0] >= len(history):
                return

            order = history[selection[0]]

            total = calculate_order_total(order)

            messagebox.showinfo(
                f"Заказ №{order['id']}",
                f"Автомобиль: {order['car']}\n"
                f"Услуга: {order['service']}\n"
                f"Статус: {order['status']}\n"
                f"Итоговая стоимость: {total} манат"
            )

        tk.Button(
            history_window,
            text="Подробнее о заказе",
            bg="red",
            fg="white",
            width=22,
            command=show_history_details
        ).pack(pady=5)

        tk.Button(
            history_window,
            text="Обновить историю",
            bg="gray",
            fg="white",
            width=22,
            command=update_history
        ).pack(pady=5)

        update_history()



    buttons = [
        ("Мои автомобили", show_cars),
        ("Услуги и цены", show_services),
        ("Мои заказы", show_orders),
        ("История заказов", show_order_history),
        ("AI-помощник Gemini", lambda: open_ai_window(client_window))
    ]

    for button_text, command in buttons:

        tk.Button(
            menu_frame,
            text=button_text,
            font=("Arial", 13),
            bg="red",
            fg="white",
            width=25,
            height=2,
            command=command
        ).pack(pady=7)



    def logout():
        client_window.destroy()

    tk.Button(
        client_window,
        text="Выйти из аккаунта",
        font=("Arial", 12),
        bg="gray",
        fg="white",
        width=20,
        command=logout
    ).pack(pady=15)

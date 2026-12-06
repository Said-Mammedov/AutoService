import tkinter as tk
from tkinter import messagebox, simpledialog

from database import (
    load_orders,
    update_order_status,
    add_inspection,
    add_repair_task,
    update_task_status,
    add_repair_part,
    delete_repair_part,
    calculate_order_total,
    load_services,
    add_service,
    update_service,
    delete_service
)


BG_COLOR = "black"
FG_COLOR = "white"
BUTTON_COLOR = "darkred"


def open_mechanic_window(username):

    mechanic_window = tk.Toplevel()
    mechanic_window.title("AutoService - Панель механика")
    mechanic_window.geometry("1000x750")
    mechanic_window.configure(bg=BG_COLOR)

    selected_order_id = None
    displayed_orders = []

    # Заголовок

    tk.Label(
        mechanic_window,
        text="ПАНЕЛЬ МЕХАНИКА",
        font=("Arial", 22, "bold"),
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(pady=10)

    tk.Label(
        mechanic_window,
        text=f"Добро пожаловать, {username}!",
        font=("Arial", 12),
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(pady=5)

    # Основная часть

    main_frame = tk.Frame(mechanic_window, bg=BG_COLOR)
    main_frame.pack(fill="both", expand=True, padx=15, pady=10)

    left_frame = tk.Frame(main_frame, bg=BG_COLOR)
    left_frame.pack(side="left", fill="y", padx=10)

    tk.Label(
        left_frame,
        text="Список заказов",
        font=("Arial", 15, "bold"),
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(pady=5)

    # Поиск по госномеру

    tk.Label(
        left_frame,
        text="Поиск по госномеру:",
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(anchor="w", pady=3)

    search_entry = tk.Entry(
        left_frame,
        width=35,
        bg="gray20",
        fg=FG_COLOR,
        insertbackground=FG_COLOR
    )
    search_entry.pack(pady=5)

    orders_listbox = tk.Listbox(
        left_frame,
        width=35,
        height=18,
        bg="gray15",
        fg=FG_COLOR,
        font=("Arial", 10)
    )
    orders_listbox.pack(pady=5)

    right_frame = tk.Frame(main_frame, bg=BG_COLOR)
    right_frame.pack(side="left", fill="both", expand=True, padx=10)

    order_info = tk.Label(
        right_frame,
        text="Выберите заказ",
        font=("Arial", 13, "bold"),
        bg=BG_COLOR,
        fg=FG_COLOR,
        justify="left",
        anchor="w"
    )
    order_info.pack(fill="x", pady=5)

    # Статус заказа

    tk.Label(
        right_frame,
        text="Статус заказа:",
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(anchor="w", pady=3)

    status_var = tk.StringVar()
    status_var.set("Новая заявка")

    statuses = [
        "Новая заявка",
        "Принята",
        "На осмотре",
        "В ремонте",
        "Ожидает деталей",
        "Завершена",
        "Отклонена"
    ]

    status_menu = tk.OptionMenu(
        right_frame,
        status_var,
        *statuses
    )
    status_menu.config(
        bg="gray25",
        fg=FG_COLOR,
        width=25
    )
    status_menu.pack(anchor="w", pady=3)

    def change_status():

        if selected_order_id is None:
            messagebox.showwarning("Ошибка", "Выберите заказ")
            return

        update_order_status(
            selected_order_id,
            status_var.get()
        )

        messagebox.showinfo("Готово", "Статус заказа изменён")
        refresh_orders(search_entry.get())

    tk.Button(
        right_frame,
        text="Сохранить статус",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=change_status
    ).pack(anchor="w", pady=5)

    # Результат осмотра

    tk.Label(
        right_frame,
        text="Результат осмотра:",
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(anchor="w", pady=5)

    inspection_entry = tk.Entry(
        right_frame,
        width=55,
        bg="gray20",
        fg=FG_COLOR,
        insertbackground=FG_COLOR
    )
    inspection_entry.pack(anchor="w", pady=3)

    def save_inspection():

        if selected_order_id is None:
            messagebox.showwarning("Ошибка", "Выберите заказ")
            return

        inspection = inspection_entry.get().strip()

        if not inspection:
            messagebox.showwarning("Ошибка", "Введите результат осмотра")
            return

        add_inspection(selected_order_id, inspection)

        messagebox.showinfo("Готово", "Осмотр сохранён")
        refresh_orders(search_entry.get())

    tk.Button(
        right_frame,
        text="Сохранить осмотр",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=save_inspection
    ).pack(anchor="w", pady=5)

    # Ремонтные работы

    tk.Label(
        right_frame,
        text="Ремонтные работы:",
        font=("Arial", 12, "bold"),
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(anchor="w", pady=5)

    tasks_listbox = tk.Listbox(
        right_frame,
        width=65,
        height=5,
        bg="gray15",
        fg=FG_COLOR
    )
    tasks_listbox.pack(anchor="w", pady=3)

    def add_task():

        if selected_order_id is None:
            messagebox.showwarning("Ошибка", "Выберите заказ")
            return

        task_name = simpledialog.askstring(
            "Новая работа",
            "Введите название работы:"
        )

        if not task_name:
            return

        price = simpledialog.askfloat(
            "Стоимость",
            "Введите стоимость работы в манатах:"
        )

        if price is None or price < 0:
            messagebox.showwarning("Ошибка", "Неверная стоимость")
            return

        add_repair_task(
            selected_order_id,
            task_name,
            price
        )

        show_order(selected_order_id)

    def complete_task():

        if selected_order_id is None:
            messagebox.showwarning("Ошибка", "Выберите заказ")
            return

        selected = tasks_listbox.curselection()

        if not selected:
            messagebox.showwarning("Ошибка", "Выберите работу")
            return

        task_index = selected[0]

        update_task_status(
            selected_order_id,
            task_index,
            "Выполнена"
        )

        show_order(selected_order_id)

    task_buttons = tk.Frame(right_frame, bg=BG_COLOR)
    task_buttons.pack(anchor="w", pady=5)

    tk.Button(
        task_buttons,
        text="Добавить работу",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=add_task
    ).pack(side="left", padx=3)

    tk.Button(
        task_buttons,
        text="Отметить выполненной",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=complete_task
    ).pack(side="left", padx=3)

    # Запчасти

    tk.Label(
        right_frame,
        text="Запчасти:",
        font=("Arial", 12, "bold"),
        bg=BG_COLOR,
        fg=FG_COLOR
    ).pack(anchor="w", pady=5)

    parts_listbox = tk.Listbox(
        right_frame,
        width=65,
        height=5,
        bg="gray15",
        fg=FG_COLOR
    )
    parts_listbox.pack(anchor="w", pady=3)

    def add_part():

        if selected_order_id is None:
            messagebox.showwarning("Ошибка", "Выберите заказ")
            return

        part_name = simpledialog.askstring(
            "Новая запчасть",
            "Введите название запчасти:"
        )

        if not part_name:
            return

        price = simpledialog.askfloat(
            "Стоимость",
            "Введите стоимость запчасти в манатах:"
        )

        if price is None or price < 0:
            messagebox.showwarning("Ошибка", "Неверная стоимость")
            return

        add_repair_part(
            selected_order_id,
            part_name,
            price
        )

        show_order(selected_order_id)

    def remove_part():

        if selected_order_id is None:
            messagebox.showwarning("Ошибка", "Выберите заказ")
            return

        selected = parts_listbox.curselection()

        if not selected:
            messagebox.showwarning("Ошибка", "Выберите запчасть")
            return

        part_index = selected[0]

        answer = messagebox.askyesno(
            "Удаление",
            "Вы действительно хотите удалить эту запчасть?"
        )

        if answer:
            delete_repair_part(
                selected_order_id,
                part_index
            )

            show_order(selected_order_id)

    part_buttons = tk.Frame(right_frame, bg=BG_COLOR)
    part_buttons.pack(anchor="w", pady=5)

    tk.Button(
        part_buttons,
        text="Добавить запчасть",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=add_part
    ).pack(side="left", padx=3)

    tk.Button(
        part_buttons,
        text="Удалить запчасть",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=remove_part
    ).pack(side="left", padx=3)

    # Общая стоимость

    total_label = tk.Label(
        right_frame,
        text="Общая стоимость: 0 манат",
        font=("Arial", 13, "bold"),
        bg=BG_COLOR,
        fg="green"
    )
    total_label.pack(anchor="w", pady=10)

    # Показ информации о заказе

    def show_order(order_id):

        nonlocal selected_order_id

        selected_order_id = order_id

        orders = load_orders()

        for order in orders:

            if order["id"] == order_id:

                car = order.get("car", "Не указан")

                info = (
                    f"Заказ №{order['id']}\n"
                    f"Клиент: {order['username']}\n"
                    f"Автомобиль: {car}\n"
                    f"Услуга: {order.get('service', '')}\n"
                    f"Цена услуги: {order.get('service_price', 0)} манат\n"
                    f"Статус: {order.get('status', '')}\n"
                    f"Осмотр: {order.get('inspection', '')}"
                )

                order_info.config(text=info)

                status_var.set(order.get("status", "Новая заявка"))

                inspection_entry.delete(0, tk.END)
                inspection_entry.insert(
                    0,
                    order.get("inspection", "")
                )

                # Работы

                tasks_listbox.delete(0, tk.END)

                for task in order.get("tasks", []):

                    task_text = (
                        f"{task['name']} | "
                        f"{task.get('price', 0)} манат | "
                        f"{task.get('status', '')}"
                    )

                    tasks_listbox.insert(tk.END, task_text)

                # Запчасти

                parts_listbox.delete(0, tk.END)

                for part in order.get("parts", []):

                    part_text = (
                        f"{part['name']} | "
                        f"{part.get('price', 0)} манат"
                    )

                    parts_listbox.insert(tk.END, part_text)

                # Общая стоимость

                total = calculate_order_total(order)

                total_label.config(
                    text=f"Общая стоимость: {total} манат"
                )

                return

    # Поиск и обновление заказов

    def normalize_plate(plate):

        return "".join(
            character
            for character in str(plate).upper()
            if character.isalnum()
        )

    def refresh_orders(search_text=""):

        orders_listbox.delete(0, tk.END)

        displayed_orders.clear()

        orders = load_orders()

        search_number = normalize_plate(search_text)

        for order in orders:

            car = str(order.get("car", "Не указан"))

            if search_number:

                car_number = normalize_plate(car)

                if search_number not in car_number:
                    continue

            displayed_orders.append(order)

            text = (
                f"№{order['id']} | "
                f"{order['username']} | "
                f"{car}"
            )

            orders_listbox.insert(tk.END, text)

        if not displayed_orders:
            orders_listbox.insert(
                tk.END,
                "Заказы не найдены"
            )

    def search_orders():

        search_text = search_entry.get().strip()

        if not search_text:
            messagebox.showwarning(
                "Поиск",
                "Введите госномер автомобиля"
            )
            return

        refresh_orders(search_text)

    def reset_search():

        search_entry.delete(0, tk.END)
        refresh_orders()

    # Кнопка поиска

    tk.Button(
        left_frame,
        text="Найти",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        width=15,
        command=search_orders
    ).pack(pady=3)

    search_entry.bind(
        "<Return>",
        lambda event: search_orders()
    )

    # Выбор заказа

    def select_order(event):

        selected = orders_listbox.curselection()

        if not selected:
            return

        index = selected[0]

        if index < len(displayed_orders):
            show_order(displayed_orders[index]["id"])

    orders_listbox.bind("<<ListboxSelect>>", select_order)

    # Управление услугами

    def manage_services():

        services_window = tk.Toplevel(mechanic_window)
        services_window.title("Управление услугами")
        services_window.geometry("450x500")
        services_window.configure(bg=BG_COLOR)

        tk.Label(
            services_window,
            text="Управление услугами",
            font=("Arial", 17, "bold"),
            bg=BG_COLOR,
            fg=FG_COLOR
        ).pack(pady=10)

        services_listbox = tk.Listbox(
            services_window,
            width=45,
            height=15,
            bg="gray15",
            fg=FG_COLOR
        )
        services_listbox.pack(pady=10)

        displayed_services = []

        # Сортировка

        sort_var = tk.StringVar()
        sort_var.set("Без сортировки")

        sort_menu = tk.OptionMenu(
            services_window,
            sort_var,
            "Без сортировки",
            "Название: А-Я",
            "Название: Я-А",
            "Цена: по возрастанию",
            "Цена: по убыванию"
        )

        sort_menu.config(
            bg="gray25",
            fg=FG_COLOR
        )

        sort_menu.pack(pady=5)

        def refresh_services():

            services_listbox.delete(0, tk.END)

            services = load_services()

            displayed_services.clear()

            for index, service in enumerate(services):
                displayed_services.append((index, service))

            sort_type = sort_var.get()

            if sort_type == "Название: А-Я":

                displayed_services.sort(
                    key=lambda x: x[1]["name"].lower()
                )

            elif sort_type == "Название: Я-А":

                displayed_services.sort(
                    key=lambda x: x[1]["name"].lower(),
                    reverse=True
                )

            elif sort_type == "Цена: по возрастанию":

                displayed_services.sort(
                    key=lambda x: x[1]["price"]
                )

            elif sort_type == "Цена: по убыванию":

                displayed_services.sort(
                    key=lambda x: x[1]["price"],
                    reverse=True
                )

            for index, service in displayed_services:

                services_listbox.insert(
                    tk.END,
                    f"{service['name']} - {service['price']} манат"
                )

        def change_sort(*args):
            refresh_services()

        sort_var.trace_add("write", change_sort)

        # Добавление услуги

        def add_new_service():

            name = simpledialog.askstring(
                "Новая услуга",
                "Введите название услуги:",
                parent=services_window
            )

            if not name:
                return

            price = simpledialog.askfloat(
                "Цена",
                "Введите стоимость услуги:",
                parent=services_window
            )

            if price is None or price < 0:
                messagebox.showwarning(
                    "Ошибка",
                    "Неверная стоимость"
                )
                return

            add_service(name, price)
            refresh_services()

        # Изменение услуги

        def edit_service():

            selected = services_listbox.curselection()

            if not selected:
                messagebox.showwarning(
                    "Ошибка",
                    "Выберите услугу"
                )
                return

            selected_index = selected[0]

            original_index, service = displayed_services[selected_index]

            name = simpledialog.askstring(
                "Изменение услуги",
                "Новое название:",
                initialvalue=service["name"],
                parent=services_window
            )

            if not name:
                return

            price = simpledialog.askfloat(
                "Изменение цены",
                "Новая стоимость:",
                initialvalue=service["price"],
                parent=services_window
            )

            if price is None or price < 0:
                messagebox.showwarning(
                    "Ошибка",
                    "Неверная стоимость"
                )
                return

            update_service(original_index, name, price)
            refresh_services()

        # Удаление услуги

        def remove_service():

            selected = services_listbox.curselection()

            if not selected:
                messagebox.showwarning(
                    "Ошибка",
                    "Выберите услугу"
                )
                return

            selected_index = selected[0]

            original_index, service = displayed_services[selected_index]

            answer = messagebox.askyesno(
                "Удаление",
                "Удалить выбранную услугу?",
                parent=services_window
            )

            if answer:
                delete_service(original_index)
                refresh_services()

        # Кнопки управления

        buttons_frame = tk.Frame(
            services_window,
            bg=BG_COLOR
        )
        buttons_frame.pack(pady=5)

        tk.Button(
            buttons_frame,
            text="Добавить",
            bg=BUTTON_COLOR,
            fg=FG_COLOR,
            command=add_new_service
        ).pack(side="left", padx=3)

        tk.Button(
            buttons_frame,
            text="Изменить",
            bg=BUTTON_COLOR,
            fg=FG_COLOR,
            command=edit_service
        ).pack(side="left", padx=3)

        tk.Button(
            buttons_frame,
            text="Удалить",
            bg=BUTTON_COLOR,
            fg=FG_COLOR,
            command=remove_service
        ).pack(side="left", padx=3)

        refresh_services()

    # Нижние кнопки

    bottom_frame = tk.Frame(
        mechanic_window,
        bg=BG_COLOR
    )

    # Закрепляем панель внизу окна и резервируем для неё место.

    bottom_frame.pack(
        side="bottom",
        fill="x",
        pady=10,
        before=main_frame
    )

    tk.Button(
        bottom_frame,
        text="Обновить заказы",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=reset_search
    ).pack(side="left", padx=5)

    tk.Button(
        bottom_frame,
        text="Управление услугами",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=manage_services
    ).pack(side="left", padx=5)

    tk.Button(
        bottom_frame,
        text="Выйти",
        bg=BUTTON_COLOR,
        fg=FG_COLOR,
        command=mechanic_window.destroy
    ).pack(side="left", padx=5)

    refresh_orders()
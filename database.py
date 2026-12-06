import json
import os




BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(BASE_DIR, "data")

USERS_FILE = os.path.join(DATA_FOLDER, "users.json")
CARS_FILE = os.path.join(DATA_FOLDER, "cars.json")
SERVICES_FILE = os.path.join(DATA_FOLDER, "services.json")
ORDERS_FILE = os.path.join(DATA_FOLDER, "orders.json")




DEFAULT_SERVICES = [
    {"name": "Замена масла", "price": 30},
    {"name": "Диагностика двигателя", "price": 50},
    {"name": "Замена тормозных колодок", "price": 80},
    {"name": "Замена аккумулятора", "price": 25},
    {"name": "Проверка подвески", "price": 40}
]




def create_database():

    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    files = [
        USERS_FILE,
        CARS_FILE,
        ORDERS_FILE
    ]

    for file_path in files:
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump([], file)

    if not os.path.exists(SERVICES_FILE):
        with open(SERVICES_FILE, "w", encoding="utf-8") as file:
            json.dump(
                DEFAULT_SERVICES,
                file,
                ensure_ascii=False,
                indent=4
            )




def load_users():

    create_database()

    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_users(users):

    create_database()

    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)


def register_user(username, password):

    username = username.strip().title()

    users = load_users()

    for user in users:
        if user["username"].casefold() == username.casefold():
            return False

    new_user = {
        "username": username,
        "password": password,
        "role": "client"
    }

    users.append(new_user)
    save_users(users)

    return True


def login_user(username, password):

    username = username.strip().title()

    users = load_users()

    for user in users:
        if (
            user["username"].casefold() == username.casefold()
            and user["password"] == password
        ):
            return user

    return None


def create_mechanic_account(username, password):

    username = username.strip().title()

    users = load_users()

    for user in users:
        if user["username"].casefold() == username.casefold():
            return False

    new_user = {
        "username": username,
        "password": password,
        "role": "mechanic"
    }

    users.append(new_user)
    save_users(users)

    return True




def load_cars():

    create_database()

    try:
        with open(CARS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_cars(cars):

    create_database()

    with open(CARS_FILE, "w", encoding="utf-8") as file:
        json.dump(cars, file, ensure_ascii=False, indent=4)


def add_car(username, brand, model, year, plate):

    cars = load_cars()

    new_car = {
        "username": username,
        "brand": brand,
        "model": model,
        "year": year,
        "plate": plate
    }

    cars.append(new_car)
    save_cars(cars)

    return True


def get_user_cars(username):

    cars = load_cars()
    user_cars = []

    for car in cars:
        if car["username"] == username:
            user_cars.append(car)

    return user_cars


def update_car(username, car_index, brand, model, year, plate):

    cars = load_cars()
    user_cars = []

    for car in cars:
        if car["username"] == username:
            user_cars.append(car)

    if 0 <= car_index < len(user_cars):

        selected_car = user_cars[car_index]

        selected_car["brand"] = brand
        selected_car["model"] = model
        selected_car["year"] = year
        selected_car["plate"] = plate

        save_cars(cars)
        return True

    return False


def delete_car(username, car_index):

    cars = load_cars()
    user_cars = []

    for car in cars:
        if car["username"] == username:
            user_cars.append(car)

    if 0 <= car_index < len(user_cars):

        car_to_delete = user_cars[car_index]
        cars.remove(car_to_delete)

        save_cars(cars)
        return True

    return False




def load_services():

    create_database()

    try:
        with open(SERVICES_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_services(services):

    create_database()

    with open(SERVICES_FILE, "w", encoding="utf-8") as file:
        json.dump(services, file, ensure_ascii=False, indent=4)


def add_service(name, price):

    services = load_services()

    new_service = {
        "name": name,
        "price": price
    }

    services.append(new_service)
    save_services(services)

    return True


def update_service(index, name, price):

    services = load_services()

    if 0 <= index < len(services):

        services[index]["name"] = name
        services[index]["price"] = price

        save_services(services)
        return True

    return False


def delete_service(index):

    services = load_services()

    if 0 <= index < len(services):

        services.pop(index)
        save_services(services)

        return True

    return False




def load_orders():

    create_database()

    try:
        with open(ORDERS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_orders(orders):

    create_database()

    with open(ORDERS_FILE, "w", encoding="utf-8") as file:
        json.dump(orders, file, ensure_ascii=False, indent=4)


def create_order(username, car, service, service_price=0):

    orders = load_orders()

    new_id = 1

    for order in orders:
        if order["id"] >= new_id:
            new_id = order["id"] + 1

    new_order = {
        "id": new_id,
        "username": username,
        "car": car,
        "service": service,
        "service_price": service_price,
        "status": "Новая заявка",
        "inspection": "",
        "tasks": [],
        "parts": []
    }

    orders.append(new_order)
    save_orders(orders)

    return True


def get_user_orders(username):

    orders = load_orders()
    user_orders = []

    for order in orders:
        if order["username"] == username:
            user_orders.append(order)

    return user_orders


def update_order_status(order_id, new_status):

    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:

            order["status"] = new_status
            save_orders(orders)

            return True

    return False




def add_inspection(order_id, inspection):

    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:

            order["inspection"] = inspection
            save_orders(orders)

            return True

    return False




def add_repair_task(order_id, task_name, price=0):

    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:

            if "tasks" not in order:
                order["tasks"] = []

            new_task = {
                "name": task_name,
                "price": price,
                "status": "Ожидает выполнения"
            }

            order["tasks"].append(new_task)
            save_orders(orders)

            return True

    return False


def update_task_status(order_id, task_index, new_status="Выполнена"):

    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:

            tasks = order.get("tasks", [])

            if 0 <= task_index < len(tasks):

                tasks[task_index]["status"] = new_status
                save_orders(orders)

                return True

    return False




def add_repair_part(order_id, part_name, price):

    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:

            if "parts" not in order:
                order["parts"] = []

            new_part = {
                "name": part_name,
                "price": price
            }

            order["parts"].append(new_part)
            save_orders(orders)

            return True

    return False


def delete_repair_part(order_id, part_index):

    orders = load_orders()

    for order in orders:
        if order["id"] == order_id:

            parts = order.get("parts", [])

            if 0 <= part_index < len(parts):

                parts.pop(part_index)
                save_orders(orders)

                return True

    return False




def calculate_order_total(order):

    total = order.get("service_price", 0)

    for task in order.get("tasks", []):
        total += task.get("price", 0)

    for part in order.get("parts", []):
        total += part.get("price", 0)

    return total



create_database()

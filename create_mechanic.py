from database import create_mechanic_account

username = input("Введите логин механика: ")
password = input("Введите пароль механика: ")

if create_mechanic_account(username, password):
    print("Аккаунт механика успешно создан!")
else:
    print("Такой логин уже существует!")

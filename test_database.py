import sys
from pathlib import Path


PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER))

import database


def test_register_and_login_user(tmp_path, monkeypatch):



    data_folder = tmp_path / "data"

    monkeypatch.setattr(
        database,
        "DATA_FOLDER",
        str(data_folder)
    )

    monkeypatch.setattr(
        database,
        "USERS_FILE",
        str(data_folder / "users.json")
    )

    monkeypatch.setattr(
        database,
        "CARS_FILE",
        str(data_folder / "cars.json")
    )

    monkeypatch.setattr(
        database,
        "SERVICES_FILE",
        str(data_folder / "services.json")
    )

    monkeypatch.setattr(
        database,
        "ORDERS_FILE",
        str(data_folder / "orders.json")
    )



    database.create_database()



    result = database.register_user(
        "testuser",
        "12345"
    )

    assert result is True



    result = database.register_user(
        "testuser",
        "54321"
    )

    assert result is False



    user = database.login_user(
        "testuser",
        "12345"
    )

    assert user is not None
    assert user["username"] == "Testuser"
    assert user["role"] == "client"



    user = database.login_user(
        "testuser",
        "wrongpassword"
    )

    assert user is None
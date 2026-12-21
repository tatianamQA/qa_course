import pytest
import allure
import homework_30 as app


@pytest.fixture
def conn():
    connection = app.get_connection()
    app.create_table(connection)
    yield connection
    connection.close()


@allure.feature("Підключення до бази")
def test_db_connection(conn):
    with conn.cursor() as cursor:
        with allure.step("Відправити запит SELECT 1"):
            cursor.execute("SELECT 1")
        with allure.step("Перевірити, що база відповіла 1"):
            assert cursor.fetchone()[0] == 1


@allure.feature("Збереження розрахунків")
def test_insert_calculation(conn):
    with allure.step("Зберегти 2 + 3 в базу"):
        new_id = app.insert_calculation(conn, 2, 3, "+")

    with allure.step("Прочитати запис по id"):
        row = app.get_calculation(conn, new_id)

    with allure.step("Перевірити, що запис є і результат 5"):
        assert row is not None
        assert row[3] == "+"
        assert row[4] == 5


@allure.feature("Читання розрахунків")
def test_select_all_calculations(conn):
    with allure.step("Зберегти 10 / 2 і 4 * 4"):
        id1 = app.insert_calculation(conn, 10, 2, "/")
        id2 = app.insert_calculation(conn, 4, 4, "*")
    with allure.step("Отримати id  всіх записів з бази"):
        all_ids = [row[0] for row in app.get_all_calculations(conn)]

    with allure.step("Перевірити, що обидва id є в списку"):
        assert id1 in all_ids
        assert id2 in all_ids


@allure.feature("Зміна розрахунків")
def test_update_calculation(conn):
    with allure.step("Зберегти  1 + 1"):
        new_id = app.insert_calculation(conn, 1, 1, "+")
    with allure.step("Змінити запис на 9 - 3"):
        is_updated = app.update_calculation(conn, new_id, 9, 3, "-")
    with allure.step("Прочитати запис по id"):
        row = app.get_calculation(conn, new_id)
    with allure.step("Перевірити, що запис змінився і результат 6"):
        assert is_updated is True
        assert row[3] == "-"
        assert row[4] == 6


@allure.feature("Видалення розрахунків")
def test_delete_calculation(conn):
    with allure.step("Зберегти 7 * 7"):
        new_id = app.insert_calculation(conn, 7, 7, "*")
    with allure.step("Видалити запис по id"):
        is_deleted = app.delete_calculation(conn, new_id)
    with allure.step("Перевірити, що запису більше немає"):
        assert is_deleted is True
        assert app.get_calculation(conn, new_id) is None


@allure.feature("Збереження розрахунків")
def test_division_by_zero_not_saved(conn):
    with allure.step("Спробувати зберегти 5 / 0 і отримати ValueError "):
        with pytest.raises(ValueError):
            app.insert_calculation(conn, 5, 0, "/")




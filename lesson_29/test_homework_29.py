import pytest
import homework_29 as app


@pytest.fixture
def conn():
    connection = app.get_connection()
    app.create_table(connection)
    yield connection
    connection.close()


def test_db_connection(conn):
    with conn.cursor() as cursor:
        cursor.execute("SELECT 1")
        assert cursor.fetchone()[0] == 1


def test_table_creation(conn):
    new_id = app.insert_calculation(conn, 2,3, "+")
    row = app.get_calculation(conn, new_id)

    assert row is not None
    assert row[3] == "+"
    assert row[4] == 5


def test_select_all_calculations(conn):
    id1 = app.insert_calculation(conn, 10, 2, "/")
    id2 = app.insert_calculation(conn, 4, 4, "*")

    all_ids = [row[0] for row in app.get_all_calculations(conn)]

    assert id1 in all_ids
    assert id2 in all_ids


def test_update_calculation(conn):
    new_id = app.insert_calculation(conn, 1, 1, "+")

    is_updated = app.update_calculation(conn, new_id, 9, 3, "-")
    row = app.get_calculation(conn, new_id)

    assert is_updated is True
    assert row[3] == "-"
    assert row[4] == 6


def test_delete_calculation(conn):
    new_id = app.insert_calculation(conn, 7, 7, "*")

    is_deleted = app.delete_calculation(conn, new_id)

    assert is_deleted is True
    assert app.get_calculation(conn, new_id) is None


def test_division_by_zero_not_saved(conn):
    with pytest.raises(ValueError):
        app.insert_calculation(conn, 5, 0, "/")




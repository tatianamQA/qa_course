import os
from unittest import result

import psycopg2


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "calc_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "postgres"),
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def create_table(conn):
    with conn.cursor() as cursor:
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS calculations (
         id SERIAL PRIMARY KEY,
         a DOUBLE PRECISION NOT NULL,
         b DOUBLE PRECISION NOT NULL,
         operation VARCHAR(1) NOT NULL,
         result DOUBLE PRECISION NOT NULL
         )
         """)
    conn.commit()


def calculate(a, b, operation):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ValueError("Ділення на 0 неможливе")
        return a / b
    raise ValueError(f"Операція {operation} невідома")


def insert_calculation(conn, a, b, operation):
    result = calculate(a, b, operation)
    with conn.cursor() as cursor:
        cursor.execute(
            "INSERT INTO calculations (a, b, operation, result)"
            "VALUES (%s, %s, %s, %s) RETURNING id",
            (a, b, operation, result),
        )
        new_id = cursor.fetchone()[0]
    conn.commit()
    return new_id


def get_calculation(conn, calc_id):
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, a, b, operation, result FROM calculations WHERE id = %s",
            (calc_id,),
        )
        result = cursor.fetchone()
    return result


def get_all_calculations(conn):
    with conn.cursor() as cursor:
        cursor.execute("SELECT id, a, b, operation, result FROM calculations ORDER BY id")
        return cursor.fetchall()


def update_calculation(conn, calc_id, a, b, operation):
    result = calculate(a, b, operation)
    with conn.cursor() as cursor:
        cursor.execute(
            "UPDATE calculations SET a = %s, b = %s, operation = %s, result = %s "
            "WHERE id = %s",
            (a, b, operation, result, calc_id),
        )
        updated = cursor.rowcount
    conn.commit()
    return updated == 1


def delete_calculation(conn, calc_id):
    with conn.cursor() as cursor:
        cursor.execute("DELETE FROM calculations WHERE id = %s", (calc_id,))
        deleted = cursor.rowcount
    conn.commit()
    return deleted == 1


if __name__ == "__main__":
    connection = get_connection()
    create_table(connection)

    new_id = insert_calculation(connection, 10, 5, "+")
    print(f"Збережено розрахунок з id={new_id}")

    print("Всі розрахунки в базв:")
    for row in get_all_calculations(connection):
        print(row)

    connection.close()

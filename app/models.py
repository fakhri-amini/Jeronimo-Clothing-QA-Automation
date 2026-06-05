import mysql.connector

from app.config import (
    DB_HOST,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)


def get_connection():

    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

def get_products():

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            id,
            nama_menu,
            harga
        FROM products
    """

    cursor.execute(query)

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return products

def get_product_by_id(product_id):

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            id,
            nama_menu,
            harga
        FROM products
        WHERE id = %s
    """

    cursor.execute(query, (product_id,))

    product = cursor.fetchone()

    cursor.close()
    connection.close()

    return product
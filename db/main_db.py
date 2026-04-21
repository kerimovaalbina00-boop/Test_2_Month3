import sqlite3
from db import queries
from config import path_db


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_products)
    conn.commit()
    conn.close()


def add_product(product):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_product, (product,))
    conn.commit()
    product_id = cursor.lastrowid 
    conn.close()
    return product_id


def get_products(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "all":
        cursor.execute(queries.select_products)
    elif filter_type == "completed":
        cursor.execute(queries.select_products_completed)
    else:
        cursor.execute(queries.select_products_uncompleted)

    product_id = cursor.fetchall()
    conn.close()
    return product_id


def update_product(product_id, completed):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute("UPDATE products SET completed = ? WHERE id = ?",(completed, product_id))
    conn.commit()
    conn.close()


def delete_product(product_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_product, (product_id,))
    conn.commit()
    conn.close()
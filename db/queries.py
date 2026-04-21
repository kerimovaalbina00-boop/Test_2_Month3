create_products = """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    productlist TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
"""

insert_product = "INSERT INTO products (productlist) VALUES (?)"

select_products = "SELECT id, productlist, completed FROM products"
select_products_completed = "SELECT id, productlist, completed FROM products WHERE completed = 1"
select_products_uncompleted = "SELECT id, productlist, completed FROM products WHERE completed = 0"

update_product = "UPDATE products SET completed = ? WHERE id = ?"

delete_product = "DELETE FROM products WHERE id = ?"










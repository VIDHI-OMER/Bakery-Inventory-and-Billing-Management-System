
from db import get_connection

def add_product(name, category, price, stock):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO products (name, category, price, stock) VALUES (%s,%s,%s,%s)",
                (name, category, price, stock))
    cur.close()
    conn.close()

def get_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

def update_product(pid, price, stock):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE products SET price=%s, stock=%s WHERE id=%s",
                (price, stock, pid))
    cur.close()
    conn.close()

def delete_product(pid):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE id=%s", (pid,))
    cur.close()
    conn.close()

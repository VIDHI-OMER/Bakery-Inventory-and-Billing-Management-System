
from db import get_connection

def create_order(pid, qty):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT price, stock FROM products WHERE id=%s", (pid,))
    row = cur.fetchone()
    if not row:
        return "Invalid ID"

    price, stock = row
    if stock < qty:
        return "Not enough stock"

    total = price * qty

    cur.execute("INSERT INTO orders (product_id, quantity, total_price) VALUES (%s,%s,%s)",
                (pid, qty, total))
    cur.execute("UPDATE products SET stock = stock - %s WHERE id=%s",
                (qty, pid))

    cur.close()
    conn.close()
    return f"Order placed! Total = {total}"

def view_orders():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT o.id, p.name, o.quantity, o.total_price, o.order_date FROM orders o JOIN products p ON o.product_id=p.id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

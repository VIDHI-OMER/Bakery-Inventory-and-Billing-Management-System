
import tkinter as tk
from tkinter import messagebox, ttk
import product, order
from db import get_connection
import os

def init_db():
    try:
        conn = get_connection(use_database=False)
        cur = conn.cursor()
        with open("create_tables.sql") as f:
            sql = f.read()
        for stmt in sql.split(";"):
            if stmt.strip():
                cur.execute(stmt)
        messagebox.showinfo("Success", "Database initialized successfully!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def ui_add_product():
    win = tk.Toplevel(root)
    win.title("Add Product")

    tk.Label(win, text="Name").grid(row=0, column=0)
    tk.Label(win, text="Category").grid(row=1, column=0)
    tk.Label(win, text="Price").grid(row=2, column=0)
    tk.Label(win, text="Stock").grid(row=3, column=0)

    name = tk.Entry(win)
    cat = tk.Entry(win)
    price = tk.Entry(win)
    stock = tk.Entry(win)

    name.grid(row=0, column=1)
    cat.grid(row=1, column=1)
    price.grid(row=2, column=1)
    stock.grid(row=3, column=1)

    def save():
        product.add_product(name.get(), cat.get(), float(price.get()), int(stock.get()))
        messagebox.showinfo("Success", "Product added!")

    tk.Button(win, text="Add", command=save).grid(row=4, column=0, columnspan=2)

def ui_view_products():
    win = tk.Toplevel(root)
    win.title("Products")

    cols = ("ID", "Name", "Category", "Price", "Stock")
    tree = ttk.Treeview(win, columns=cols, show="headings")
    for c in cols:
        tree.heading(c, text=c)
    tree.pack(fill=tk.BOTH, expand=True)

    data = product.get_products()
    for row in data:
        tree.insert("", tk.END, values=row)

def ui_update_product():
    win = tk.Toplevel(root)
    win.title("Update Product")

    tk.Label(win, text="Product ID").grid(row=0, column=0)
    tk.Label(win, text="New Price").grid(row=1, column=0)
    tk.Label(win, text="New Stock").grid(row=2, column=0)

    pid = tk.Entry(win)
    price = tk.Entry(win)
    stock = tk.Entry(win)

    pid.grid(row=0, column=1)
    price.grid(row=1, column=1)
    stock.grid(row=2, column=1)

    def upd():
        product.update_product(int(pid.get()), float(price.get()), int(stock.get()))
        messagebox.showinfo("Success", "Product updated!")

    tk.Button(win, text="Update", command=upd).grid(row=3, column=0, columnspan=2)

def ui_delete_product():
    win = tk.Toplevel(root)
    win.title("Delete Product")

    tk.Label(win, text="Product ID").grid(row=0, column=0)
    pid = tk.Entry(win)
    pid.grid(row=0, column=1)

    def delete():
        product.delete_product(int(pid.get()))
        messagebox.showinfo("Success", "Deleted!")

    tk.Button(win, text="Delete", command=delete).grid(row=1, column=0, columnspan=2)

def ui_create_order():
    win = tk.Toplevel(root)
    win.title("Create Order")

    tk.Label(win, text="Product ID").grid(row=0, column=0)
    tk.Label(win, text="Quantity").grid(row=1, column=0)

    pid = tk.Entry(win)
    qty = tk.Entry(win)

    pid.grid(row=0, column=1)
    qty.grid(row=1, column=1)

    def place():
        result = order.create_order(int(pid.get()), int(qty.get()))
        messagebox.showinfo("Message", result)

    tk.Button(win, text="Place Order", command=place).grid(row=2, column=0, columnspan=2)

def ui_view_orders():
    win = tk.Toplevel(root)
    win.title("Orders")

    cols = ("Order ID", "Product", "Qty", "Total", "Date")
    tree = ttk.Treeview(win, columns=cols, show="headings")
    for c in cols:
        tree.heading(c, text=c)
    tree.pack(fill=tk.BOTH, expand=True)

    data = order.view_orders()
    for row in data:
        tree.insert("", tk.END, values=row)

root = tk.Tk()
root.title("Bakery Management System")
root.geometry("400x450")

tk.Button(root, text="Initialize DB", width=25, command=init_db).pack(pady=10)
tk.Button(root, text="Add Product", width=25, command=ui_add_product).pack(pady=10)
tk.Button(root, text="View Products", width=25, command=ui_view_products).pack(pady=10)
tk.Button(root, text="Update Product", width=25, command=ui_update_product).pack(pady=10)
tk.Button(root, text="Delete Product", width=25, command=ui_delete_product).pack(pady=10)
tk.Button(root, text="Create Order", width=25, command=ui_create_order).pack(pady=10)
tk.Button(root, text="View Orders", width=25, command=ui_view_orders).pack(pady=10)

root.mainloop()

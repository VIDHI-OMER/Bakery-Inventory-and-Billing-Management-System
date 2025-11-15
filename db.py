
import json
import mysql.connector

def load_config():
    with open("config.json") as f:
        return json.load(f)

def get_connection(use_database=True):
    cfg = load_config()

    conn_args = {
        "host": cfg["host"],
        "port": cfg["port"],
        "user": cfg["user"],
        "password": cfg["password"],
        "autocommit": True
    }
    if use_database:
        conn_args["database"] = cfg["database"]

    try:
        return mysql.connector.connect(**conn_args)
    except:
        conn_args.pop("database", None)
        return mysql.connector.connect(**conn_args)

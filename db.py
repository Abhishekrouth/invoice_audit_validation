import sqlite3

database="accounts.db"

def get_connection():
    return sqlite3.connect(database)    
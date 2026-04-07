import sqlite3
from flask import g

DATABASE = "medicine.db"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db
def init_db():
    db=get_db()
    db.execute('PRAGMA foreign_keys=ON')
    with open('schema.sql','r') as f:
        db.executescript(f.read())
    db.commit()

def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()
import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import Body, FastAPI

app = FastAPI()
DB = Path(__file__).with_name("data") / "todo.sqlite3"
DB.parent.mkdir(exist_ok=True)
  

def query(sql, params=()):
    with closing(sqlite3.connect(DB)) as db, db:
        db.row_factory = sqlite3.Row
        return db.execute(sql, params).fetchall()


query("""CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed INTEGER NOT NULL DEFAULT 0
)""")


def item(row):
    return {**dict(row), "completed": bool(row["completed"])}


def first(rows):
    if rows:
        return item(rows[0])


@app.post("/items")
def create(title=Body(...), description=Body(None), completed=Body(False)):
    rows = query(
        """
            INSERT INTO items (title, description, completed)
            VALUES (?, ?, ?)
            RETURNING *
        """,
        (title, description, completed)
    )
    return first(rows)


@app.get("/items")
def list_items():
    return [item(row) for row in query("SELECT * FROM items")]


@app.get("/items/{item_id}")
def get(item_id):
    return first(query("SELECT * FROM items WHERE id=?", (item_id,)))


@app.put("/items/{item_id}")
def replace(item_id, title=Body(...), description=Body(None), completed=Body(False)):
    rows = query(
        """
            UPDATE items
            SET title=?, description=?, completed=?
            WHERE id=?
            RETURNING *
        """,
        (title, description, completed, item_id)
    )
    return first(rows)


@app.delete("/items/{item_id}")
def delete(item_id):
    query("DELETE FROM items WHERE id=?", (item_id,))

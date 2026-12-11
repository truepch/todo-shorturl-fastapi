from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sqlite3
import os

app = FastAPI(title="ToDo Service with SQLite")

# ===== Модель для задачи =====
class TodoItem(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

# ===== Подключение к SQLite =====
os.makedirs("data", exist_ok=True)
conn = sqlite3.connect("data/todo.db", check_same_thread=False)
cur = conn.cursor()

# ===== Создаем таблицу, если её нет =====
cur.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT 0
)
""")
conn.commit()

# ===== POST /items =====
@app.post("/items")
def create_item(item: TodoItem):
    cur.execute(
        "INSERT INTO items (title, description, completed) VALUES (?, ?, ?)",
        (item.title, item.description, item.completed)
    )
    conn.commit()
    item_id = cur.lastrowid
    return {
        "id": item_id,
        "title": item.title,
        "description": item.description,
        "completed": item.completed
    }

# ===== GET /items =====
@app.get("/items")
def get_items():
    cur.execute("SELECT id, title, description, completed FROM items")
    rows = cur.fetchall()
    items = []
    for row in rows:
        items.append({
            "id": row[0],
            "title": row[1],
            "description": row[2],
            "completed": bool(row[3])
        })
    return items

# ===== GET /items/{item_id} =====
@app.get("/items/{item_id}")
def get_item(item_id: int):
    cur.execute("SELECT id, title, description, completed FROM items WHERE id = ?", (item_id,))
    row = cur.fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "completed": bool(row[3])
    }

# ===== PUT /items/{item_id} =====
@app.put("/items/{item_id}")
def update_item(item_id: int, item: TodoItem):
    cur.execute("SELECT id FROM items WHERE id = ?", (item_id,))
    if cur.fetchone() is None:
        raise HTTPException(status_code=404, detail="Item not found")

    cur.execute(
        "UPDATE items SET title = ?, description = ?, completed = ? WHERE id = ?",
        (item.title, item.description, item.completed, item_id)
    )
    conn.commit()
    return {
        "id": item_id,
        "title": item.title,
        "description": item.description,
        "completed": item.completed
    }

# ===== DELETE /items/{item_id} =====
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    cur.execute("SELECT id FROM items WHERE id = ?", (item_id,))
    if cur.fetchone() is None:
        raise HTTPException(status_code=404, detail="Item not found")

    cur.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    return {"message": "Item deleted"}

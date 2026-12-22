import sqlite3

conn = sqlite3.connect("tasks.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    done INTEGER NOT NULL DEFAULT 0,
    priority INTEGER NOT NULL DEFAULT 1
)
""")

cur.execute("DELETE FROM tasks")

cur.executemany(
    "INSERT INTO tasks (title, done, priority) VALUES (?, ?, ?)",
    [
        ("Сделать лабораторную", 0, 3),
        ("Написать отчёт", 1, 2),
        ("Подготовиться к экзамену", 0, 1),
        ("Проверить почту", 1, 3),
        ("Купить продукты", 0, 2),
    ]
)
conn.commit()

print("\n=== 3. SELECT * (все записи) ===")
cur.execute("SELECT * FROM tasks")
rows = cur.fetchall()
for row in rows:
    print(row)

print("\n=== 4. SELECT с WHERE (done = 0) ===")
cur.execute("SELECT * FROM tasks WHERE done = 0")
rows = cur.fetchall()
for row in rows:
    print(row)

print("\n=== 5. UPDATE (id = 1, done = 1) ===")
cur.execute("UPDATE tasks SET done = 1 WHERE id = 1")
conn.commit()
print("Обновлено строк:", cur.rowcount)

cur.execute("SELECT * FROM tasks WHERE id = 1")
print(cur.fetchone())

print("\n=== 6. DELETE (id = 5) ===")
cur.execute("DELETE FROM tasks WHERE id = 5")
conn.commit()
print("Удалено строк:", cur.rowcount)

print("\n=== Итоговая таблица ===")
cur.execute("SELECT * FROM tasks")
for row in cur.fetchall():
    print(row)

conn.close()
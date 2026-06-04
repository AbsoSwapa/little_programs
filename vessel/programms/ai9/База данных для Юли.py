import sqlite3

conn = sqlite3.connect('baza.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS toasters (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    model TEXT,
    problem TEXT,
    parts_needed TEXT,
    fixed TEXT DEFAULT 'Нет'
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    surname TEXT,
    address TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    surname TEXT,
    address TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS work_schedule (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    person_id INTEGER,
    work_date TEXT,
    FOREIGN KEY (person_id) REFERENCES people(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    toaster_id INTEGER,
    customer_id INTEGER,
    worker_id INTEGER,
    parts_needed TEXT,
    FOREIGN KEY (toaster_id) REFERENCES toasters(id),
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (worker_id) REFERENCES people(id)
)
''')

cursor.execute('DELETE FROM toasters')
cursor.execute('DELETE FROM people')
cursor.execute('DELETE FROM customers')
cursor.execute('DELETE FROM work_schedule')
cursor.execute('DELETE FROM orders')

cursor.execute('''
INSERT INTO toasters (model, problem, parts_needed, fixed)
VALUES ('BrandX', 'Не греет', 'Нагревательный элемент', 'Да')
''')
cursor.execute('''
INSERT INTO toasters (model, problem, parts_needed, fixed)
VALUES ('BrandY', 'Починка рычага', 'Новый нагреватель', 'Нет')
''')

cursor.execute('''
INSERT INTO people (surname, address)
VALUES ('Иванов', 'ул. Ленина, д. 10'),
       ('Петров', 'ул. Мира, д. 5')
''')

cursor.execute('''
INSERT INTO customers (surname, address)
VALUES ('Сидоров', 'ул. Победы, д. 12'),
       ('Кузнецов', 'ул. Садовая, д. 3')
''')

cursor.execute('''
INSERT INTO work_schedule (person_id, work_date)
VALUES (1, '2026-04-08')
''')
cursor.execute('''
INSERT INTO work_schedule (person_id, work_date)
VALUES (2, '2026-04-08')
''')

cursor.execute('''
INSERT INTO orders (toaster_id, customer_id, worker_id, parts_needed)
VALUES (1, 1, 1, 'Нагревательный элемент'),
       (2, 2, 2, 'Новый нагреватель')
''')

conn.commit()


print("--- Отдел 1: Тостеры ---")
for row in cursor.execute('SELECT model, problem, parts_needed, fixed FROM toasters'):
    print(row)

print("\n--- Отдел 2: Люди (Работники) ---")
for row in cursor.execute('SELECT surname, address FROM people'):
    print(row)

print("\n--- Заказчики ---")
for row in cursor.execute('SELECT surname, address FROM customers'):
    print(row)

print("\n--- Расписание работы ---")
for row in cursor.execute('''
SELECT p.surname AS Работник, ws.work_date AS Дата
FROM work_schedule ws
JOIN people p ON ws.person_id = p.id
'''):
    print(row)

print("\n--- Заказы (Общий отдел) ---")
for row in cursor.execute('''
SELECT 
    t.model AS Тостер,
    c.surname AS Заказчик,
    p.surname AS Исполнитель,
    o.parts_needed AS Детали
FROM orders o
JOIN toasters t ON o.toaster_id = t.id
JOIN customers c ON o.customer_id = c.id
JOIN people p ON o.worker_id = p.id
'''):
    print(row)

conn.close()
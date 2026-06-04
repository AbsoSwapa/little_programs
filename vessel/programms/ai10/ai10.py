import sqlite3

# Подключение к базе данных (создаст файл db.sqlite3 в текущей папке)
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Создание таблиц по описанию ER-диаграммы
# Таблицы для первой части
cursor.execute('''
CREATE TABLE IF NOT EXISTS Product (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Plant (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    has_free_space BOOLEAN NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Warehouse (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    has_free_space BOOLEAN NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Driver (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    vehicle_type TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Vehicle (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    brand TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS DriverVehicle (
    driver_id INTEGER,
    vehicle_id INTEGER,
    PRIMARY KEY (driver_id, vehicle_id),
    FOREIGN KEY (driver_id) REFERENCES Driver(id) ON DELETE CASCADE,
    FOREIGN KEY (vehicle_id) REFERENCES Vehicle(id) ON DELETE CASCADE
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS ProductStockMove (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    warehouse_id INTEGER,
    plant_id INTEGER,
    driver_id INTEGER,
    vehicle_id INTEGER,
    quantity INTEGER NOT NULL DEFAULT 1,
    move_date TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (product_id) REFERENCES Product(id) ON DELETE CASCADE,
    FOREIGN KEY (warehouse_id) REFERENCES Warehouse(id) ON DELETE SET NULL,
    FOREIGN KEY (plant_id) REFERENCES Plant(id) ON DELETE SET NULL,
    FOREIGN KEY (driver_id) REFERENCES Driver(id) ON DELETE SET NULL,
    FOREIGN KEY (vehicle_id) REFERENCES Vehicle(id) ON DELETE SET NULL
)
''')

# Таблицы для второй части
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

# Удаляем данные из таблиц перед вставкой (по желанию)
cursor.execute('DELETE FROM toasters')
cursor.execute('DELETE FROM people')
cursor.execute('DELETE FROM customers')
cursor.execute('DELETE FROM work_schedule')
cursor.execute('DELETE FROM orders')

# Вставка данных в таблицы первой части
cursor.execute("INSERT INTO Plant (name, city, has_free_space) VALUES (?, ?, ?)", ("Завод А", "Москва", 1))
cursor.execute("INSERT INTO Warehouse (name, city, has_free_space) VALUES (?, ?, ?)", ("Склад 1", "Москва", 1))
cursor.execute("INSERT INTO Product (name, price) VALUES (?, ?)", ("Товар X", 199.99))
cursor.execute("INSERT INTO Vehicle (brand) VALUES (?)", ("Mercedes",))
cursor.execute("INSERT INTO Driver (full_name, vehicle_type) VALUES (?, ?)", ("Иванов Иван Иванович", "Грузовик"))

# Пример связывания водителя с машиной (однажды)
cursor.execute("INSERT INTO DriverVehicle (driver_id, vehicle_id) VALUES (?, ?)", (1, 1))
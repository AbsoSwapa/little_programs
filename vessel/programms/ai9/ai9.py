import sqlite3

# Подключение к базе данных (создаст файл db.sqlite3 в текущей папке)
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Создание таблиц по описанию ER-диаграммы
cursor.execute('''
CREATE TABLE IF NOT EXISTS Product (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Plant (  -- завод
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

# Связь: водитель может водить конкретную машину
cursor.execute('''
CREATE TABLE IF NOT EXISTS DriverVehicle (
    driver_id INTEGER,
    vehicle_id INTEGER,
    PRIMARY KEY (driver_id, vehicle_id),
    FOREIGN KEY (driver_id) REFERENCES Driver(id) ON DELETE CASCADE,
    FOREIGN KEY (vehicle_id) REFERENCES Vehicle(id) ON DELETE CASCADE
)
''')

# Связь: продукт может быть связан с складом/заводом и водителем+машиной, которые привезли продукт
# Продукт хранится на складе/при отправке со склада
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

# Пример простых индексов (не обязательно, но полезно)
cursor.execute('CREATE INDEX IF NOT EXISTS idx_product_name ON Product(name)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_plant_city ON Plant(city)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_warehouse_city ON Warehouse(city)')

conn.commit()

# Пример вставки данных (показывает структуру заполнения)
cursor.execute("INSERT INTO Plant (name, city, has_free_space) VALUES (?, ?, ?)", ("Завод А", "Москва", 1))
cursor.execute("INSERT INTO Warehouse (name, city, has_free_space) VALUES (?, ?, ?)", ("Склад 1", "Москва", 1))
cursor.execute("INSERT INTO Product (name, price) VALUES (?, ?)", ("Товар X", 199.99))
cursor.execute("INSERT INTO Vehicle (brand) VALUES (?)", ("Mercedes",))
cursor.execute("INSERT INTO Driver (full_name, vehicle_type) VALUES (?, ?)", ("Иванов Иван Иванович", "Грузовик"))

conn.commit()

# Пример связывания водителя с машиной (однажды)
cursor.execute("INSERT INTO DriverVehicle (driver_id, vehicle_id) VALUES (?, ?)", (1, 1))
conn.commit()

# Пример записи перемещения продукта со склада на завод водителем на машине
cursor.execute('''
INSERT INTO ProductStockMove (
    product_id, warehouse_id, plant_id, driver_id, vehicle_id, quantity
) VALUES (?, ?, ?, ?, ?, ?)
''', (1, 1, None, 1, 1, 2))
conn.commit()

# Закрываем курсор/соединение (не забывайте об этом в реальном коде)
cursor.close()
conn.close()
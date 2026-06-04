import sqlite3

# Создаем подключение к базе данных
conn = sqlite3.connect('important_data.db')
cursor = conn.cursor()

# Создаем таблицу для важной информации о клиентах
cursor.execute('''
CREATE TABLE important_clients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
''')

# Создаем таблицу для важных заказов
cursor.execute('''
CREATE TABLE important_orders (
    id INTEGER PRIMARY KEY,
    client_id INTEGER,
    product_id INTEGER,
    order_date TEXT NOT NULL,
    FOREIGN KEY (client_id) REFERENCES important_clients (id)
)
''')

# Создаем таблицу для важных продуктов
cursor.execute('''
CREATE TABLE important_products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
''')

# Функция для добавления важной информации
def add_important_client(name, email):
    cursor.execute('''
    INSERT INTO important_clients (name, email) VALUES (?, ?)
    ''', (name, email))
    conn.commit()

def add_important_order(client_id, product_id, order_date):
    cursor.execute('''
    INSERT INTO important_orders (client_id, product_id, order_date) VALUES (?, ?, ?)
    ''', (client_id, product_id, order_date))
    conn.commit()

def add_important_product(name, price):
    cursor.execute('''
    INSERT INTO important_products (name, price) VALUES (?, ?)
    ''', (name, price))
    conn.commit()

# Пример добавления данных
add_important_client('Иван Иванов', 'ivan@example.com')
add_important_product('Товар 1', 100.00)
add_important_order(1, 1, '2023-10-01')

# Закрываем соединение с базой данных
conn.close()
